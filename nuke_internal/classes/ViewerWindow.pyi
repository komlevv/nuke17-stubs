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

class ViewerWindow(object):
    """
    ViewerWindow
    """
    def __hash__(self, ) -> Any:
        """
        Return hash(self).
        """
        ...
    def frameControl(self,i) -> Any:
        """
        self.frameControl(i) -> True.

        i is an integer indicating viewer frame control 'button' to execute:

           -6 go to start
           -5 play reverse
           -4 go to previous keyframe
           -3 step back by increment
           -2 go back previous keyframe or increment, whichever is closer
           -1 step back one frame

            0 stop

           +1 step forward one frame
           +2 go to next keyframe or increment, whichever is closer
           +3 step forward by increment
           +4 go to next keyframe
           +5 play forward
           +6 go to end
        """
        ...
    def play(self,*args: Any, **kwargs: Any) -> Any:
        """
        Play forward (1) or reverse (0).
        """
        ...
    def stop(self,*args: Any, **kwargs: Any) -> Any:
        """
        Stop playing.
        """
        ...
    def view(self,) -> Any:
        """
        self.view() -> string name of 'current' multi-view view.
        """
        ...
    def setView(self,s) -> Any:
        """
        self.setView(s) -> set 'current' multi-view view to 's'.
        """
        ...
    def nextView(self,) -> Any:
        """
        self.nextView() -> switch to next view in settings Views list.
        """
        ...
    def previousView(self,) -> Any:
        """
        self.previousView() -> switch to previous view in settings Views list.
        """
        ...
    def node(self,) -> Node:
        """
        self.node() -> Node.
        Returns the Viewer node currently associated with this window.
        @return: Node.
        """
        ...
    def activateInput(self, input:int, secondary:bool=False) -> None:
        """
        self.activateInput(input, secondary=False) -> None
        Set the given viewer input to be active - i. e. show its image in the output window.
        @param input: The viewer input number, starting with 0 for the first.  If the input is not
        connected, a ValueError exception is raised.
        @param secondary: True if the input should be connected as the secondary (wipe) input, or
        False to connect it as the primary input (the default).
        @return: None
        """
        ...
    def activeInput(self, secondary:int=False) -> int:
        """
        self.activeInput(secondary=False) -> int
        Returns the currently active input of the viewer - i. e. the one with its image in the output window.
        @param secondary: True to return the index of the active secondary (wipe) input, or False (the default)
        to return the primary input.
        @return: int: The currently active input of the viewer, starting with 0 for the first, or None if no input is active.
        """
        ...
    def getGeometry(self,) -> list:
        """
        self.getGeometry() -> None
        Returns the a list of geometry nodes attached with this viewer
        @return: Nodes: a list of the geometry nodes.
        """
        ...
    def getGLCameraMatrix(self,) -> Any:
        """
        self.getGLCameraMatrix() -> Matrix4
        Return the world transformations of the current GL viewer camera.
        @return: Matrix4: GL camera world transformation.
        """
        ...
    def getCurrentErrorMessage(self,) -> str:
        """
        self.getCurrentErrorMessage() -> Error.
        Returns the error currently displayed in this viewer.
        @return: Error string if an error is present, otherwise None.
        """
        ...
    def showOverlay(self, show:bool) -> bool:
        """
        self.showOverlay(show) -> Bool.
        Activates or deactivates the overlay in the viewer.
        @param show: True to activate the overlay, False to deactivate the overlay.
        @return: True if the overlay was activated or deactivated, False otherwise.
        """
        ...
    def isOverlayShown(self,) -> bool:
        """
        self.isOverlayShown() -> Bool.
        @return: True if the overlay is visible, False otherwise.
        """
        ...
    def hideStatusMessage(self,) -> None:
        """
        self.hideStatusMessage() -> None.
        Hides the status message in the viewer.
        @return: None.
        """
        ...
    def showStatusMessage(self,) -> None:
        """
        self.showStatusMessage() -> None.
        Shows the status message in the viewer.
        @return: None.
        """
        ...
    def getStatusMessage(self,) -> str:
        """
        self.getStatusMessage() -> str.
        @return: The status message in the viewer.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
