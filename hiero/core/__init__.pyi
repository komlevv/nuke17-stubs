"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations

import sys
import typing
from typing import *

# Constants
GUI = True
env = {'VersionDate': '', 'VersionMajor': '', 'VersionMinor': '', 'VersionRelease': '', 'VersionString': '', 'VersionPhaseNumber': '', 'ProductName': '', 'ApplicationName': '', 'HomeDirectory': '', 'SystemMemory': '', 'Features': ''}


# Functions
def LUTGroup(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def LUTs(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def PaintBlendModeName(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def SequenceAutoDiskCacheModeFromString(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def SequenceAutoDiskCacheModeToString(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def ViewerProcessNameFromDisplayTransformName(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def _Project_extractSettings(self) -> dict:
    """
    self.extractSettings() -> returns a dict of the project's settings.     @return: dict
  
    """
    ...

def __EffectTrackItem_name(self) -> str:
    """
    self.name() -> Get the name of the effect's node.

    @return: string
    """
    ...

def __EffectTrackItem_setName(self, name) -> Any:
    """
    self.setName() -> Set the name of the effect's node.
    """
    ...

def __TrackItem_unlinkAll(self) -> Any:
    """
    self.unlinkAll() -> Unlink all track items that are linked to this one.
    """
    ...

def __VideoTrack_addMethods() -> Any:
    """

    """
    ...

def __createClip_wrapper(func) -> Any:
    """

    """
    ...

def _projectSetting(project, func) -> Any:
    """

    """
    ...

def _setFindMethods() -> Any:
    """

    """
    ...

def addPathRemap(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def addPluginPath(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def afterEffectCreated(effectItem) -> Any:
    """
    Perform timeline specific operation for the given soft effect
    that has just been created.
    @param effectItem: the effect that has just been created
    """
    ...

def closeAllProjects(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def conformer() -> Conformer:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def defaultFrameRates() -> tuple:
    """
    hiero.core.defaultFrameRates() -> returns the list of frame rates displayed in Hiero's user interface.

    @return: tuple of floats
    """
    ...

def effectInputSourceCoods(effectItem:Iterable) -> Any:
    """
    Find the track item linked to the given effectItem and return the coordinates of its 
    source clip  mapped to the sequence output format space. If there is no linked track item,
    the coordinates of the sequence format is returned.
    @param effectItem: a soft effect in a sequence
    """
    ...

def executeEffectNode(effectNode:Node, frames:int) -> Any:
    """
    Execute a node belonging to a soft effect in the timeline. This is similar
    to the nuke.execute() function.
    @param effectNode: the node to execute
    @param frames: a sequence of frame numbers to execute
    """
    ...

def executeInMainThread(call, *args, **kwargs) -> Any:
    """
    Execute the callable 'call' with optional arguments 'args' and named arguments 'kwargs' in
    the main thread and return immediately.
    Note that this method expects a single item for args or a tuple, and a dictionary for kwargs.
    It will not accept anything else.

    Examples of how to use this method (that work):
  
    def someMethod(firstParameter, kwArg0=None, kwArg1=None)
      print( firstParameter )
  
    executeInMainThread(someMethod, "First positional parameter")
    executeInMainThread(someMethod, "First positional parameter", {'kwArg0': "arg0"})
    executeInMainThread(someMethod, ("First positional parameter", "kwArg0 passed as positional parameter"))
    executeInMainThread(someMethod, ("First positional parameter", "kwArg0 passed as positional parameter"), {'kwArg1': "arg1 as well"})
    executeInMainThread(someMethod, "First positional parameter", {'kwArg1': "arg1"})

    An example of what won't work:
  
    executeInMainThread(someMethod, "First positional parameter", "Second positional parameter")

    The above fails because the second parameter to executeInMainThread must be a dictionary.
    """
    ...

def executeInMainThreadWithResult(call, *args, **kwargs) -> Any:
    """
    Execute the callable 'call' with optional arguments 'args' and named arguments 'kwargs' in
    the main thread and wait for the result.
    Note that this method expects a single item for args or a tuple, and a dictionary for kwargs.
    It will not accept anything else.

    Examples of how to use this method (that work):
  
    def someMethod(firstParameter, kwArg0=None, kwArg1=None)
      print( firstParameter )
      return kwArg1
  
    result = executeInMainThreadWithResult(someMethod, "First positional parameter")
    result = executeInMainThreadWithResult(someMethod, "First positional parameter", {'kwArg0': "arg0"})
    result = executeInMainThreadWithResult(someMethod, ("First positional parameter", "kwArg0 passed as positional parameter"))
    result = executeInMainThreadWithResult(someMethod, ("First positional parameter", "kwArg0 passed as positional parameter"), {'kwArg1': "arg1 as well"})
    result = executeInMainThreadWithResult(someMethod, "First positional parameter", {'kwArg1': "arg1"})

    An example of what won't work:
  
    result = executeInMainThreadWithResult(someMethod, "First positional parameter", "Second positional parameter")

    The above fails because the second parameter to executeInMainThread must be a dictionary.
    """
    ...

def filenameList(directory:str, splitSequences:Optional[list] = None=False, returnDirectories:Optional[list] = None=True, returnHiddenFiles:Optional[list] = None=True) -> Any:
    """
    hiero.core.filenameList(directory, splitSequences, returnDirectories, returnHiddenFiles) -> Returns a list of strings representing the items found in the specified directory, putting image sequences together as one element.

    @param directory: path to the directory to query

    @param splitSequences: optional, defaults to False. If set to True, then splits broken image sequences up. Otherwise, broken sequences create only one entry in the returned list

    @param returnDirectories: optional, defaults to True. If set to True, sub directories will be included in the returned list

    @param returnHiddenFiles: optional, defaults to True. If set to True, hidden/system files will be returned in the list

    For a directory with the following items:
    item1.txt
    item2.txt
    quicktime.mov
    highres1.dpx

    You'd get a tuple with the same list of items (txt files are recognized as not being image sequences).

    With a directory with the following items:
      * quicktime.mov
      * highres1.dpx
      * highres2.dpx
      * highres3.dpx
      * highres4.dpx
      * highres5.dpx

    You'd get a tuple with:
    ("quicktime.mov", "highres#.dpx 1-4")

    If you had the following in a directory:
      * highres1.dpx
      * highres2.dpx

      * highres4.dpx
      * highres5.dpx

    Note the missing 3 in the above list.
    If you set splitSequences to False, you'd get:
    ("highres#.dpx 1-5")

    If instead you set splitSequences to True, you'd get:
    ("highres#.dpx 1-3", "highres#.dpx 4-5")

    If you had a directory with this:
      * highres001.dpx
      * highres002.dpx
      * highres003.dpx
      * highres004.dpx
      * highres005.dpx

    You'd get a tuple like this:
    ("highres###.dpx 1-5")

    If you had a directory with this:
      * highres99.dpx
      * highres100.dpx

    You'd get this:
    ("highres#.dpx 99-100")

    In the above example, the sequence number crosses over from 2 digits to 3, so it is treated as one and the number of hashes (#) is put to 1, which means the number is wild.

    If instead you had a directory with this:
      * highres099.dpx
      * highres100.dpx

    You'd get this:
    ("highres###.dpx 99-100")

    Note that in this last example, the 99 is prefixed with 0.
    """
    ...

def findItemByGuid(guid, *_args, **kwargs) -> Any:
    """
    Find an item matching a guid. This searches all open projects. The other
    arguments are passed as keyword arguments.
    """
    ...

def findItemsInProject(proj=None=None, filter:Optional[list] = None=None, partialName:Optional[str] = None=None, verbose:Optional[int] = None=0) -> list:
    """
    findItemsInProject -> Returns all items in a Project's clipsBin. 
    User can filter by a specific type(s) or by partial name, and optionally print a verbose log to the output window.
    Takes up to 4 keyword arguments : Project object, a string, a type or an array of strings for filter type, partial name of item, and a bool to enable/disable verbose mode
    Returns an array of items. Note: to find Tags in a Project, use the findProjectTags method.

    @param proj: hiero.core.Project object, to find the items on. If None, then the last project in the currently loaded projects will be used.
    @param filter: optional. Used to filter the returned list. Can be None, a case insensitive single string or type, or a list of case insensitive strings and types.
    @param partialName: optional string. If specified, objects will only be returned if their name contains this string.
    @param verbose: optional value. If not None/False/0, findItems will print out information as it searches.
    @return: list of objects.

    Example uses:

    allItems = findItemsInProject(myProj)
    allSeqsAndTracksWith30SecInName = findItemsInProject(myProj, ['sequences', 'Tracks'], '30Sec', 1)
    allTracks = findItemsInProject(myProj, "Track")
    videoTracks = findItemsInProject(myProj, "VideoTrack")
    sequences = findItemsInProject(myProj, "Sequence") # Can also use plural: 'Sequences'
    sequences = findItemsInProject(myProj, hiero.core.Sequence)
    sequencesAndClips = findItemsInProject(myProj, [hiero.core.Sequence, hiero.core.Clip])
    binsOnly = findItemsInProject(myProj, hiero.core.Bin)

    hiero.core.findItems is deprecated. Please use hiero.core.findItemsInProject instead.
    """
    ...

def findItemsByGuid(guids, *args, **kwargs) -> Any:
    """
    Find all items matching a list of guids. This searches all open projects.
    The other arguments are the same as those to findItemsInProject.
    """
    ...

def findItemsInBin(rootBin:Bin, filter:Optional[list] = None=None, partialName:Optional[str] = None=None, verbose:Optional[int] = None=0) -> list:
    """
    findItemsInBin(rootBin, filter=None, partialName=None, verbose=0) -> Returns all items recursively in a Bin, found in rootBin.
    @param rootBin: hiero.core.Bin object, to find the items on.
    @param filter: optional. Used to filter the returned list. Can be None, a case insensitive single string or type, or a list of case insensitive strings and types.
    @param partialName: optional string. If specified, objects will only be returned if their name contains this string.
    @param verbose: optional value. If not None/False/0, findItems will print out information as it searches.
    @return: list of objects.

    Example uses:
    myBin = hiero.core.projects()[0].clipsBin()[0] # A hiero.core.Bin object
    allItemsInMyBin = findItemsInBin(myBin)    
    allClipsAndSequencesInMyBin = findItemsInBin(myBin, filter = [hiero.core.Sequence, hiero.core.Clip])
    allClipsWithPartialName = findItems(myProj, 'clips', 'C00')
    allSubBinsOnly = findItems(myProj, hiero.core.Bin)
    """
    ...

def findItemsInProject(proj=None=None, filter:Optional[list] = None=None, partialName:Optional[str] = None=None, verbose:Optional[int] = None=0) -> list:
    """
    findItemsInProject -> Returns all items in a Project's clipsBin. 
    User can filter by a specific type(s) or by partial name, and optionally print a verbose log to the output window.
    Takes up to 4 keyword arguments : Project object, a string, a type or an array of strings for filter type, partial name of item, and a bool to enable/disable verbose mode
    Returns an array of items. Note: to find Tags in a Project, use the findProjectTags method.

    @param proj: hiero.core.Project object, to find the items on. If None, then the last project in the currently loaded projects will be used.
    @param filter: optional. Used to filter the returned list. Can be None, a case insensitive single string or type, or a list of case insensitive strings and types.
    @param partialName: optional string. If specified, objects will only be returned if their name contains this string.
    @param verbose: optional value. If not None/False/0, findItems will print out information as it searches.
    @return: list of objects.

    Example uses:

    allItems = findItemsInProject(myProj)
    allSeqsAndTracksWith30SecInName = findItemsInProject(myProj, ['sequences', 'Tracks'], '30Sec', 1)
    allTracks = findItemsInProject(myProj, "Track")
    videoTracks = findItemsInProject(myProj, "VideoTrack")
    sequences = findItemsInProject(myProj, "Sequence") # Can also use plural: 'Sequences'
    sequences = findItemsInProject(myProj, hiero.core.Sequence)
    sequencesAndClips = findItemsInProject(myProj, [hiero.core.Sequence, hiero.core.Clip])
    binsOnly = findItemsInProject(myProj, hiero.core.Bin)

    hiero.core.findItems is deprecated. Please use hiero.core.findItemsInProject instead.
    """
    ...

def findProjectTags(proj=None=None, tagName:Optional[str] = None=None, iconName:Optional[str] = None=None, verbose:Optional[int] = None=0) -> list:
    """
    findProjectTags -> Returns all Tags in a project. User can filter by tag name, icon name, and optionally print a verbose log to the output window.
    Takes up to 4 arguments : Project object, partial name of Tag, partial icon name, and a bool to enable/disable verbose mode
    Returns a list of Tag objects.

    @param proj: hiero.core.Project object, to find the items on. If None, then the last project in the currently loaded projects will be used.
    @param tagName: optional string. If specified, Tags will only be returned if their name contains this string.
    @param iconName: optional string. If specified, Tags will only be returned if their icon path contains this string.    
    @param verbose: optional value. If not None/False/0, findProjectTags will print out information as it searches.
    @return: list of Tag objects.

    Example uses:

    allTags = findItems(myProj)
    allTagsWithNameLens = findItems(myProj, tagName = 'Lens')
    allTagsWithIconPath = findItems(myProj, iconName = 'lens.png')
    """
    ...

def formats(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def getBundledNukePath() -> str:
    """
    hiero.core.getBundledNukePath() -> return the bundled Nuke executable

    @return: A string containing the bundled Nuke executable path.
    """
    ...

def getBundledPythonPath() -> str:
    """
    hiero.core.getBundledPythonPath() -> return the bundled Python executable

    @return: A string containing the bundled Python executable path.
    """
    ...

def getFilenameList(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def getLibraryDirectory(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def getPluginPath(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def getRoleColorspace(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def isHieroPlayer(*args: Any, **kwargs: Any) -> Any:
    """

    """
    ...

def isIndie(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def isNC(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def isQuickTimeFileExtension(fileExtension) -> Any:
    """
    Returns True if the fileExtension is a recognised QuickTime extension, False otherwise.
    """
    ...

def isVideoFileExtension(fileExtension) -> Any:
    """
    Returns True if the fileExtension is a recognised video format extension, i.e not an image Sequence (QuickTime/MXF/R3D media)
    """
    ...

def libraryDirectory(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def newProject(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def openProject(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def overrideApplicationSettingsSetValue() -> Any:
    """

    """
    ...

def overrideKnobDefaults(effectItem) -> Any:
    """
    Override timeline specific knob defaults for the given soft effect
    @param effectItem: the effect who's knob will be overriden
    """
    ...

def pathRemappings(*args: Any, **kwargs: Any) -> Any:
    """

    """
    ...

def pluginPath(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def presetProjects() -> tuple:
    """
    hiero.core.projects() -> returns a tuple of all of the currently loaded preset projects.


    @deprecated: Use hiero.core.projects(Project.kStartupProjects) instead

    @return: tuple of hiero.core.Project objects
    """
    ...

def project(arg__1: str) -> Project:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def projects(*args, **kwargs) -> Tuple[Project, ...]:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def quit(*args: Any, **kwargs: Any) -> Any:
    """

    """
    ...

def redo(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def redoSize(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def remapPath(*args: Any, **kwargs: Any) -> Any:
    """

    """
    ...

def setLocalisationForAllVersionsInProject(proj:Project, policy:Clip) -> Any:
    """
    Sets localisation policy for all Versions of All Clips in a project

    @param proj: hiero.core.Project
    @param: policy - the localisation policy from hiero.core.Clip. Options: kOnLocalize, kAutoLocalize, kOnDemandLocalize, kOffLocalize
    """
    ...

def setLocalisationPolicyOnBin(bin, policy:Clip, recursive:Optional[bool] = None=True, forceUpdate:str=False) -> Any:
    """
    Sets localisation policy for all Clips found in a Bin and recursively found in all Sub-Bins

    @param: clipList - a list of hiero.core.Clip objects
    @param: policy - the localisation policy from hiero.core.Clip. Options: kOnLocalize, kAutoLocalize, kOnDemandLocalize, kOffLocalize
    @param: recursive (optional, default = True) - localises all Clips found recursively in a Bin Structure
    @param: forceUpdate - if set to True the clip files will be forced to update in case the localization mode is set to 'Manual'
    """
    ...

def setLocalisationPolicyOnClip(clip:Clip, policy:Clip, forceUpdate:str) -> Any:
    """
    Set the localisation policy on a clip, optionally forcing it to update the localised
    files.

    @param: clip - a hiero.core.Clip object
    @param: policy - the localisation policy from hiero.core.Clip. Options: kOnLocalize, kAutoLocalize, kOnDemandLocalize, kOffLocalize
    @param: forceUpdate - if set to True the clip files will be forced to update in case the localization mode is set to 'Manual'
    """
    ...

def setLocalisationPolicyOnSequence(sequence:Iterable, policy:Clip, forceUpdate:str=False) -> Any:
    """
    Sets localisation policy for all Clips used by TrackItems in a Sequence with a given policy.

    @param: sequence - a hiero.core.Sequence object
    @param: policy - the localisation policy from hiero.core.Clip. Options: kOnLocalize, kAutoLocalize, kOnDemandLocalize, kOffLocalize
    @param: forceUpdate - if set to True the clip files will be forced to update in case the localization mode is set to 'Manual'
    """
    ...

def setLocalisationPolicyOnTrack(track, policy:Clip, forceUpdate:str=False) -> Any:
    """
    Sets localisation policy for all Clips used by TrackItems in a Track with a given policy.

    @param: track - a hiero.core.Track object
    @param: policy - the localisation policy from hiero.core.Clip. Options: kOnLocalize, kAutoLocalize, kOnDemandLocalize, kOffLocalize
    @param: forceUpdate - if set to True the clip files will be forced to update in case the localization mode is set to 'Manual'
    """
    ...

def setLocalisationPolicyOnTrackItem(trackItem, policy:Clip, forceUpdate:str=False) -> Any:
    """
    Sets localisation policy for the source Clip of a TrackItem

    @param: track - a  hiero.core.TrackItem object
    @param: policy - the localisation policy from hiero.core.Clip. Options: kOnLocalize, kAutoLocalize, kOnDemandLocalize, kOffLocalize
    @param: forceUpdate - if set to True the clip files will be forced to update in case the localization mode is set to 'Manual'
    """
    ...

def stopScriptAndQuit(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def undo(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...

def undoSize(*args: Any, **kwargs: Any) -> Any:
    """
    This method is unavailable in Nuke and will raise an exception if called.
    """
    ...
