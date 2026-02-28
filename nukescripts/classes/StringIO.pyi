"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import sys
import typing
from typing import *
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class StringIO(_TextIOBase):
    """
    Text I/O implementation using an in-memory buffer.

    The initial_value argument sets the value of object.  The newline
    argument is like the one of TextIOWrapper's constructor.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __next__(self, ) -> Any:
        """
        Implement next(self).
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def close(self, ) -> Any:
        """
        Close the IO object.

        Attempting any further operation after the object is closed
        will raise a ValueError.

        This method has no effect if the file is already closed.
        """
        ...
    def getvalue(self, ) -> Any:
        """
        Retrieve the entire contents of the object.
        """
        ...
    def read(self, size=-1, ) -> Any:
        """
        Read at most size characters, returned as a string.

        If the argument is negative or omitted, read until EOF
        is reached. Return an empty string at EOF.
        """
        ...
    def readline(self, size=-1, ) -> Any:
        """
        Read until newline or EOF.

        Returns an empty string if EOF is hit immediately.
        """
        ...
    def tell(self, ) -> Any:
        """
        Tell the current file position.
        """
        ...
    def truncate(self, pos=None, ) -> Any:
        """
        Truncate size to pos.

        The pos argument defaults to the current file position, as
        returned by tell().  The current file position is unchanged.
        Returns the new absolute position.
        """
        ...
    def seek(self, pos, whence=0, ) -> Any:
        """
        Change stream position.

        Seek to character offset pos relative to position indicated by whence:
            0  Start of stream (the default).  pos should be >= 0;
            1  Current position - pos must be 0;
            2  End of stream - pos must be 0.
        Returns the new absolute position.
        """
        ...
    def write(self, s, ) -> Any:
        """
        Write string to file.

        Returns the number of characters written, which is always equal to
        the length of the string.
        """
        ...
    def seekable(self, ) -> Any:
        """
        Returns True if the IO object can be seeked.
        """
        ...
    def readable(self, ) -> Any:
        """
        Returns True if the IO object can be read.
        """
        ...
    def writable(self, ) -> Any:
        """
        Returns True if the IO object can be written.
        """
        ...
    def __getstate__(self,*args: Any, **kwargs: Any) -> Any:
        """
        Helper for pickle.
        """
        ...
    def __setstate__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    @property
    def closed(self) -> Any:
        """

        """
        ...
    @property
    def newlines(self) -> Any:
        """
        Line endings translated so far.

        Only line endings translated during reading are considered.

        Subclasses should override.
        """
        ...
    @property
    def line_buffering(self) -> Any:
        """

        """
        ...
    detach: Any = None
    encoding: Any = None
    errors: Any = None
    fileno: Any = None
    flush: Any = None
    isatty: Any = None
    readlines: Any = None
    writelines: Any = None
