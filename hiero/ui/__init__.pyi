"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations

import sys
import typing
from typing import *

# Constants


# Functions
def Initialise(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def PaintBlendModeName(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def _addMenuActionR(path, action, menu, before=None) -> Any:
    """

    """
    ...

def _findMenuActionR(name, menu) -> Any:
    """

    """
    ...

def activeSequence() -> hiero.core.Sequence:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def activeView(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def addMenuAction(path, action, before=None) -> Any:
    """
    Add a QAction to the main menubar. The 'path' parameter specifies the menu to which to add the action as a '/'-separated string.
    The path may contain either internal action names or display names. e.g. 'View/Transform', or (better) 'foundry.menu.view/foundry.view.transform'."
    The optional 'before' parameter specifies the name of an item the action should be inserted before. If this is not specified, the action is appended to the menu.
    """
    ...

def browseForApplication(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def createMenuAction(name:str, method, icon:Optional[str] = None=None, path:Optional[str] = None=None) -> Any:
    """
    Creates a menu action (QAction) for use in context menus or Main menubar.
    The 'name' parameter specifies the title of the action.

    @param: name - the title of the menu action
    @param: method - the Python method which this action triggers
    @param: icon (optional) - provides an icon for the action. This can be an absolute path ('/var/tmp/myIcon.png'), or relative path ('icons:myIcon.png')
    @param: path (optional) - the path to the menu action. The action objects name will be set to this value
    """
    ...

def currentContextMenuView(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def currentViewer(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def currentWorkspace() -> str:
    """
    hiero.ui.currentWorkspace() -> Returns the name of the current Workspace.

    @return: name of current Workspace as a string
    """
    ...

def findMenuAction(name) -> Any:
    """
    Find a QAction in the main menubar. The 'name' parameter specifies the name of the action.
    The name may be either an internal action name or a display name. e.g. 'Cut', or (better) 'foundry.application.cut'."
    """
    ...

def findRegisteredAction(name) -> None:
    """
    hiero.ui.findRegisteredAction(name) -> Find the action with the given name.

    @return: a QAction, or None if not found.
    """
    ...

def findRegisteredActions(pattern) -> list:
    """
    hiero.ui.findRegisteredActions(pattern) -> Find the action that starts with the given pattern.

    @return: a QAction list or None on an error.
    """
    ...

def flushAllViewersCache(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def getContactSheetViewer(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def getFlipbook(*args: Any, **kwargs: Any) -> Any:
    """

    """
    ...

def getProjectRootInteractive(project) -> Any:
    """
    Try to get a valid root path from the project.  If the existing exportRootDirectory()
    is not set or doesn't exist, the user will be prompted to select one.  If no path
    is selected, returns None. 
    """
    ...

def getTimelineEditor(sequence: hiero.core.Sequence, creationFlag: Optional[hiero.ui.TimelineEditorCreationFlag] = None) -> hiero.ui.TimelineEditor:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def insertMenuAction(action, menu, before=None, after=None) -> Any:
    """
    Insert a QAction into the given QMenu. If strings 'before' or 'after' are specified, the action is inserted before or after the action with that name.
    If no such action is found or 'before/after' are not given, the action is appended to the menu.
    """
    ...

def isInAnyProject(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def isInAnyTimeline(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def mainWindow() -> Any:
    """
    hiero.ui.mainWindow() -> used to get Hiero's main window object.

    @return: a PySide6.QtGui.QMainWindow object
    """
    ...

def menuBar() -> Any:
    """
    hiero.ui.menuBar() -> used to get Hiero's global menu bar.

    @return: a PySide6.QtGui.QMenuBar object
    """
    ...

def monitorOutNode(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def openFileBrowser(caption:Optional[str] = None="", mode:Optional[int] = None=1, pattern:Optional[str] = None="", initialPath:Optional[str] = None="", forSave:Optional[str] = None=False, canChooseMultiple=False, sequencesEnabled:Optional[str] = None=False, mayNotExist=None=False, showAllFileTypes:Optional[str] = None=False, confirmOverwrite:Optional[list] = None=True, requiredExtension:Optional[str] = None="") -> list:
    """
    openFileBrowser(caption="", mode=1, pattern="", initialPath="", forSave=False, canChooseMultiple=False, sequencesEnabled=False, mayNotExist=False, showAllFileTypes=False, confirmOverwrite=True, requiredExtension="") -> string list.

    Displays a modal foundry file browser dialog.

    @param caption: Optional. Message to display in the dialog.
    @param mode: Optional. Selection mode (1=Files Only, 2=Directories Only, 3=Files and Directories)
    @param pattern: Optional. File filter pattern.
    @param initialPath: Optional. The selected path on dialog creation.
    @param forSave: Optional. Configure dialog for saving a file.
    @param multipleSelection: Optional. Allow selection of multiple files.
    @param sequencesEnabled: Optional. Configure file browser for showing sequences.
    @param mayNotExist: Optional. Allow return of paths that don't exist e.g. for saving.
    @param showAllFileTypes: Optional. Show all files regardless of the filter.
    @param confirmOverwrite: Optional. If file exists will ask user to confirm overwrite. If canceled the file will not be in the returned list of paths.
    @param requiredExtension: Optional. Enforce a certain file extension.
    @return: The selected files as a list of strings
    """
    ...

def openInNewViewer(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def openInOSShell(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def openInSpreadsheet(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def openInTimeline(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def openInViewer(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def openProject(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def registerAction(action) -> Any:
    """
    hiero.ui.registerAction(action) -> Register an action.
    """
    ...

def registerBinViewCustomMimeDataType(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def registerPanel(id, command) -> Any:
    """

    """
    ...

def registeredActions() -> tuple:
    """
    hiero.ui.registeredActions() -> Returns a list of all registered actions.

    @return: a tuple of QActions
    """
    ...

def renderSequenceToImage(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def resetCurrentWorkspace() -> None:
    """
    hiero.ui.resetCurrentWorkspace() -> Resets the current Workspace to its default state.

    @return: None
    """
    ...

def restorePanel(id) -> Any:
    """

    """
    ...

def saveWorkspace(name) -> None:
    """
    hiero.ui.saveWorkspace(name) -> Save the current Workspace with name.

    @return: None

    Example: hiero.ui.saveWorkspace('NewWorkspaceName')
    """
    ...

def sendToViewerA(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def sendToViewerB(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def setWorkspace(name) -> None:
    """
    hiero.ui.setWorkspace(name) -> Sets the Workspace with name, as per the name in the Workspace menu.

    @return: None

    Example: hiero.ui.setWorkspace('Reviewing')
    """
    ...

def trackNameValidator() -> Any:
    """

    """
    ...

def unregisterBinViewCustomMimeDataType(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def unregisterPanel(id, command) -> Any:
    """

    """
    ...

def updateViewer(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def windowManager(*args: Any, **kwargs: Any) -> Any:
    """

    """
    ...
