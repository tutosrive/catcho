# v0.1.0
"""Catch to avoid any 'try-except' blocks and make the code look clean

Requerimientos:
    - chromolog=>0.2.5

Historial de versiones:
    - v0.1.0: Versión inicial

Para saber más sobre el módulo, visite: [catcho](https://tutosrive.github.io/catcho/)

@author tutosrive
"""
from typing import Any, Callable
from chromolog import Print

__author__ = 'tutosrive'
__version__ = '0.1.0'
console = Print()

def internal_handler(e: Exception, *args, **kwargs) -> None:
    console.warn_bg(f'[Catcho] {args=}')
    console.warn_bg(f'[Catcho] {kwargs=}')
    console.err_bg(f'[Catcho] {e.__str__()}')

def internal_wrapper(callback: Callable, handler: Callable[[Exception | None, tuple | None, dict[str, Any] | None], Any], *args, **kwargs) -> Callable:
    try:
        callback(*args, **kwargs)
    except Exception as e:
        handler(e)

def manual_catcho(handler: Callable[[Exception | None, tuple | None, dict[str, Any] | None], Any] | None = None) -> Callable:
    """Catch exceptions manually with custom handler."""
    def top_wrapper(callback: Callable):
        def wrapper(*args, **kwargs) -> Callable: internal_wrapper(callback, handler, *args, **kwargs)
        return wrapper
    return top_wrapper

def auto_catcho(callback: Callable):
    """Catch exceptions automatically and JUST print it to console."""
    def wrapper(*args, **kwargs) -> Callable: internal_wrapper(callback, internal_handler, *args, **kwargs)
    return wrapper
