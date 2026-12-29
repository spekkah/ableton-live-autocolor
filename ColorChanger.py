import importlib.util
import os
import re
from functools import partial

import Live
from ableton.v2.control_surface import ControlSurface

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.py")
DEFAULT_THEME_REL = os.path.join("themes", "macchiato.py")
SECTION_ORDER = ("MACROGROUPS", "GROUPS", "UTILITY", "SENDS", "SINGLES")


def _load_py(path, module_name):
    spec = importlib.util.spec_from_file_location(module_name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _compile(mapping):
    compiled = []
    for kw, idx in mapping.items():
        clean = kw.strip().lower()
        if not clean:
            continue
        left = r"(?<![0-9])" if clean[0].isdigit() else r"(?<![a-z])"
        right = r"(?![0-9])" if clean[-1].isdigit() else r"(?![a-z])"
        compiled.append((re.compile(left + re.escape(clean) + right), int(idx)))
    return compiled


class ColorChanger(ControlSurface):
    def __init__(self, c_instance):
        super(ColorChanger, self).__init__(c_instance)
        self.doc = Live.Application.get_application().get_document()
        self._name_listeners = {}

        self._cfg_mtime = None
        self._theme_mtime = None
        self._theme_path = os.path.join(BASE_DIR, DEFAULT_THEME_REL)
        self._apply_on_load = True
        self._patterns = []

        self._reload_if_changed()
        self._sync_tracks(apply_colors=self._apply_on_load)
        self.doc.add_tracks_listener(self._on_tracks_changed)
        self.doc.add_return_tracks_listener(self._on_tracks_changed)

    def disconnect(self):
        try:
            self.doc.remove_tracks_listener(self._on_tracks_changed)
        except Exception:
            pass
        try:
            self.doc.remove_return_tracks_listener(self._on_tracks_changed)
        except Exception:
            pass
        for track, cb in self._name_listeners.values():
            try:
                track.remove_name_listener(cb)
            except Exception:
                pass
        self._name_listeners.clear()
        super(ColorChanger, self).disconnect()

    def _reload_if_changed(self):
        try:
            if os.path.isfile(CONFIG_PATH):
                cfg_mtime = os.path.getmtime(CONFIG_PATH)
                if cfg_mtime != self._cfg_mtime:
                    cfg = _load_py(CONFIG_PATH, "_colorchanger_cfg")
                    rel = getattr(cfg, "THEME", DEFAULT_THEME_REL)
                    self._theme_path = os.path.join(BASE_DIR, rel)
                    self._cfg_mtime = cfg_mtime
                    self._theme_mtime = None

            theme_mtime = os.path.getmtime(self._theme_path)
            if theme_mtime != self._theme_mtime:
                theme = _load_py(self._theme_path, "_colorchanger_theme")
                patterns = []
                exported = theme.export_colors()

                for section in SECTION_ORDER:
                    patterns.extend(_compile(exported.get(section, {})))
                self._patterns = patterns
                self._apply_on_load = bool(getattr(theme, "APPLY_ON_LOAD", True))
                self._theme_mtime = theme_mtime
        except Exception as err:
            self.log_message("ColorChanger theme load error: %s" % err)

    def _assign_track_color(self, track):
        try:
            name = track.name.strip().lower()
        except RuntimeError:
            return
        for pat, idx in self._patterns:
            if pat.search(name):
                if 0 <= idx <= 69 and track.color_index != idx:
                    track.color_index = idx
                return

    def _all_tracks(self):
        return list(self.doc.tracks) + list(self.doc.return_tracks)

    def _sync_tracks(self, apply_colors=False):
        self._reload_if_changed()
        tracks = self._all_tracks()
        current_ptrs = set(t._live_ptr for t in tracks)

        for ptr in list(self._name_listeners.keys()):
            if ptr not in current_ptrs:
                old_track, old_cb = self._name_listeners.pop(ptr)
                try:
                    old_track.remove_name_listener(old_cb)
                except Exception:
                    pass

        for track in tracks:
            ptr = track._live_ptr
            is_new = ptr not in self._name_listeners
            if is_new:
                cb = partial(self._on_name_changed, track)
                track.add_name_listener(cb)
                self._name_listeners[ptr] = (track, cb)
            if apply_colors and is_new:
                self._assign_track_color(track)

    def _on_tracks_changed(self):
        self.schedule_message(0, partial(self._sync_tracks, True))

    def _on_name_changed(self, track):
        self.schedule_message(0, partial(self._handle_rename, track))

    def _handle_rename(self, track):
        self._reload_if_changed()
        self._assign_track_color(track)
