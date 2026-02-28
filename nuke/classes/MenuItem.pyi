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

class MenuItem(object):
    """
    MenuItem
    """
    def __hash__(self, ) -> Any:
        """
        Return hash(self).
        """
        ...
    def setEnabled(self, enabled:bool, recursive:bool) -> Any:
        """
        self.setEnabled(enabled, recursive) -> None
        Enable or disable the item.
        @param enabled: True to enable the object; False to disable it.
        @param recursive: True to also setEnabled on submenu actions.
        """
        ...
    def setVisible(self, visible:bool) -> Any:
        """
        self.setVisible(visible) -> None
        Show or hide the item.
        @param visible: True to show the object; False to hide it.
        """
        ...
    def invoke(self,) -> Any:
        """
        self.invoke() -> None
        Perform the action associated with this menu item.
        """
        ...
    def action(self,) -> Any:
        """
        self.action() -> None
        Get the action associated with this menu item.
        """
        ...
    def name(self,) -> Any:
        """
        self.name() -> String
        Returns the name of the menu item.
        """
        ...
    def icon(self,) -> Any:
        """
        self.icon() -> String
        Returns the name of the icon on this menu item as path of the icon.
        """
        ...
    def setIcon(self, icon:str) -> Any:
        """
        self.setIcon(icon) -> None
        Set the icon on this menu item.
        @param icon: the new icon as a path
        """
        ...
    def script(self,) -> Any:
        """
        self.script() -> String
        Returns the script that gets executed for this menu item.
        """
        ...
    def setScript(self,script) -> Any:
        """
        self.setScript(script) -> None
        Set the script to be executed for this menu item.
        Note: To call a python script file, you can use the execfile() function. i.e:
        menu.setScript("execfile('script.py')")
        """
        ...
    def shortcut(self,) -> Any:
        """
        self.shortcut() -> String
        Returns the keyboard shortcut on this menu item. The format of this is the PortableText format. It will return a string such as "Ctrl+Shift+P". Note that on Mac OS X the Command key is equivalent to Ctrl.
        """
        ...
    def setShortcut(self, keySequence:str) -> Any:
        """
        self.setShortcut(keySequence) -> None
        Set the keyboard shortcut on this menu item.
        @param keySequence: the new shortcut in PortableText format, e.g. "Ctrl+Shift+P"
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
