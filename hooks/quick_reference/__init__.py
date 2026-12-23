from .hook import QuickReferenceHook

hook = QuickReferenceHook(name=__name__)

def __getattr__(name):
    return hook.plugin_events[name]

__all__ = tuple(hook.plugin_events.keys())
