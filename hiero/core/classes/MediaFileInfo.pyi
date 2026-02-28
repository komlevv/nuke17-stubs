"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import typing
from typing import *
import hiero
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class MediaFileInfo:
    """
    Object representing a single set of media files on disk. 
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def endFrame(self,) -> int:
        """
        self.endFrame() -> returns the last frame of the media source contained by this object. Note that for video formats (mov, r3d), this will always be the media's (duration - 1).

        @return: integer frame
        """
        ...
    def filename(self,) -> str:
        """
        self.filename() -> returns a path to a media source on disk. May represent multiple files, as with image sequences. The form will be one of the following, depending on the file extension of the media:
        * /somepath/file.mov
        * /somepath/imagesequence.######.dpx (1-40)

        In the case of the image sequence above, the numbers between the brackets represent the first and last frame of the sequence.

        @return: string
        """
        ...
    def startFrame(self,) -> int:
        """
        self.startFrame() -> returns the first frame of the media source contained by this object. Note that for video formats (mov, r3d), this will always be 0.

        @return: integer frame
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
