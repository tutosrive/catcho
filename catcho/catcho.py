# v0.2.0
"""Catch to avoid any 'try-except' blocks and make the code look clean

Requirements:
    - chromolog=>0.2.5

Versions:
    - v0.2.0: Add parcial support to use with Flask decoradtors
    - v0.1.0: Versión inicial

Visit: [catcho](https://tutosrive.github.io/catcho/)

@author tutosrive
"""
from typing import Any, Callable
from chromolog import Print
from functools import wraps

__author__ = 'tutosrive'
__version__ = '0.2.0'
console = Print()

def internal_handler(exception_catcho: Exception = None, *args, **kwargs) -> Any:
    data_handler: dict[str, Any] = {'error': exception_catcho.__str__() if exception_catcho else '', 'args': args, 'kwargs': kwargs}
    console.warn_bg(f'[Catcho] args={data_handler["args"]}')
    console.warn_bg(f'[Catcho] kwargs={data_handler["kwargs"]}')
    console.err_bg(f'[Catcho] error={data_handler['error']}')
    return data_handler

def internal_wrapper(callback: Callable, handler: Callable[[Exception | None, tuple | None, dict[Any, Any] | None], Any], *args, **kwargs) -> Callable:
    try: return callback(*args, **kwargs)
    except Exception as exeption_catcho: return handler(exeption_catcho, *args, **kwargs)

def manual_catcho(handler: Callable[[Exception | None, tuple | None, dict[Any, Any] | None], Any] | None = None) -> Callable:
    """Catch exceptions manually with custom handler.

    Args:
        handler (Callable[[Exception  |  None, tuple  |  None, dict[Any, Any]  |  None], Any] | None, optional): The custom function to cal when get an Exception. Defaults to None.

    Returns:
        Callable: Your handler Return
    """
    def top_wrapper(callback: Callable):
        def wrapper(*args, **kwargs) -> Callable: return internal_wrapper(callback, handler, *args, **kwargs)
        return wrapper
    return top_wrapper

def auto_catcho(callback: Callable) -> Callable:
    """Catch exceptions automatically and JUST print it to console and return a 'JSON' args, kwargs and exception message.

    Args:
        callback (Callable): Is your function decorated

    Returns:
        Callable: A 'JSON' with 'args', 'kwargs' and 'exception' message
    """
    def wrapper(*args, **kwargs) -> Callable: return internal_wrapper(callback, internal_handler, *args, **kwargs)
    return wrapper
