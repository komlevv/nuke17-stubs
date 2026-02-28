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

class WindowManager:
    """
    Global object to handle window management in Hiero. Use hiero.ui.windowManager() to get the single instance of this object to use.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def addWindow(self, window:QWidget, section:int, shortcut:str) -> Any:
        """
        self.addWindow(window, section, shortcut) -> adds a window to the window manager and insert a menu item for it into the Window menu. This will also make the window dockable with Hiero's other windows.

        @param window: QWidget object for the window
        @param section: section (either an int, or a WindowManager.WindowMenuSection) to insert the menu item into
        @param shortcut: shortcut to apply to the menu item. See the documentation on QKeySequence for more info
        """
        ...
    def popupWindow(self, window:QWidget) -> Any:
        """
        self.popupWindow(window) -> Opens the window in a floating dock panel.

        @param window: QWidget object for the window
        """
        ...
    def showWindow(self, window:QWidget) -> Any:
        """
        self.showWindow(window) -> Opens the window in its layout position or if as a floating dock panel

        @param window: QWidget object for the window
        """
        ...
    def windows(self,) -> list:
        """
        self.windows() -> Returns a list with the available widgets in WindowManager

        @return: list of the available widgets in WindowManager
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    WindowMenuSection: Any = None
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
