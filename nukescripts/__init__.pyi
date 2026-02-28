"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations

import sys
import typing
from typing import *

# Constants
PLUGINS_FILTER = ['Alembic_In', 'BlackmagicRawAPI', 'DNxHR', 'DecoderCUDA', 'DecoderOpenCL', 'InstructionSetServicesAVX', 'InstructionSetServicesAVX2', 'FnNukeCodecs', 'MultimediaCore', 'REDCuda-x64', 'REDCuda-x86', 'REDDecoder', 'REDDecoder-x64', 'REDDecoder-x86', 'REDMetal', 'REDOpenCL', 'REDOpenCL-x64', 'REDOpenCL-x86', 'REDR3D', 'REDR3D-x64', 'REDR3D-x86', 'SMDK', 'SonyRawDev']


# Functions
def PythonPanelKnobChanged(widget) -> Any:
    """

    """
    ...

def addDropDataCallback(callback) -> Any:
    """
    Add a function to the list of callbacks. This function will called whenever data is dropped onto the DAG. Override it to perform other actions.
    If you handle the drop, return True, otherwise return None.
    """
    ...

def addSnapFunc(label, func) -> Any:
    """
    addSnapFunc(label, func) -> None
    Add a new snapping function to the list.

    The label parameter is the text that will appear in (eg.) an Enumeration_Knob
    for the function. It cannot be the same as any existing snap function label
    (if it is, the function will abort without changing anything).

    The func parameter is the snapping function. It must be a callable object
    taking a single parameter: the node to perform the snapping on.
    """
    ...

def addToolsetsPanel() -> Any:
    """

    """
    ...

def allNodes(node=<Root at 0x0000022E28B8A7C0>) -> Any:
    """
    allNodes() -> iterator
    Return an iterator which yields all nodes in the current script.

    This includes nodes inside groups. They will be returned in top-down,
    depth-first order.
    """
    ...

def allNodesWithGeoSelectKnob() -> Any:
    """

    """
    ...

def allign_nodes(nodes, base) -> Any:
    """

    """
    ...

def animation_loop() -> Any:
    """

    """
    ...

def animation_negate() -> Any:
    """

    """
    ...

def animation_reverse() -> Any:
    """

    """
    ...

def anySelectedPoint(selectionThreshold=0.5) -> Any:
    """
    anySelectedPoint(selectionThreshold) -> _nukemath.Vector3
    Return a selected point from the active viewer or the first viewer with a selection.
    The selectionThreshold parameter is used when working with a soft selection.
    Only points with a selection level >= the selection threshold will be returned by this function.
    """
    ...

def anySelectedVertexInfo(selectionThreshold=0.5) -> Any:
    """
    anySelectedVertexInfo(selectionThreshold) -> VertexInfo

    Returns a single VertexInfo for a selected point. If more than one point is
    selected, one of them will be chosen arbitrarily.

    The selectionThreshold parameter is used when working with a soft selection.
    Only points with a selection level >= the selection threshold will be
    returned by this function.
    """
    ...

def autoBackdrop() -> Any:
    """
    Automatically puts a backdrop behind the selected nodes.
    The backdrop will be just big enough to fit all the select nodes in, with room
    at the top for some text in a large font.
    """
    ...

def autocrop(first=None, last=None, inc=None, layer='rgba') -> Any:
    """
    Run the CurveTool's AutoCrop function on each selected node over the
    specified frame range and channels. If the range values are None, the
    project first_frame and last_frame are used; if inc is None, 1 is used.
    After execution, the CurveTool AutoCrop results are copied into a Crop
    node attached to each selected node.
    """
    ...

def averageNormal(vertexSelection) -> Any:
    """
    averageNormal(selectionThreshold -> _nukemath.Vector3
    Return a _nukemath.Vector3 which is the average of the normals of all selected points
    """
    ...

def average_normal(vertex_selection: nukescripts.geosnap3d.GeoVertexSelection) -> nukemath.Vector3:
    """
    Return a _nukemath.Vector3 which is the average of the normals of all selected points
    """
    ...

def bboxToTopLeft(height:int|float, roi) -> Any:
    """
    Convert the roi passed from a origin at the bottom left to the top left.
    Also replaces the r and t keys with w and h keys.
    @param height: the height used to determine the top.
    @param roi: the roi with a bottom left origin, must have x, y, r & t keys.
    @result dict with x, y, w & h keys
    """
    ...

def branch() -> Any:
    """

    """
    ...

def buildPresetDeletePanel() -> Any:
    """

    """
    ...

def buildPresetFileList(fullPath) -> Any:
    """

    """
    ...

def buildPresetLoadPanel() -> Any:
    """

    """
    ...

def buildPresetSavePanel(nodeName, node=None) -> Any:
    """

    """
    ...

def buildUserPresetDeletePanel() -> Any:
    """

    """
    ...

def buildUserPresetLoadPanel() -> Any:
    """

    """
    ...

def cache_particles_panel(particleCacheNode) -> Any:
    """

    """
    ...

def calcAveragePosition(vertexSelection) -> Any:
    """
    Calculate the average position of all points.

    @param points: An iterable sequence of _nukemath.Vector3 objects.
    @return: A _nukemath.Vector3 containing the average of all the points.
    """
    ...

def calcBounds(vertexSelection) -> Any:
    """

    """
    ...

def calcRotationVector(vertexSelection, norm) -> Any:
    """

    """
    ...

def calc_average_position(vertex_selection: nukescripts.geosnap3d.GeoVertexSelection) -> Any:
    """
    Calculate the average position of all points.

    @param points: An iterable sequence of _nukemath.Vector3 objects.
    @return: A _nukemath.Vector3 containing the average of all the points.
    """
    ...

def calc_bounds(vertex_selection: nukescripts.geosnap3d.GeoVertexSelection) -> nukemath.Vector3:
    """
    Get the size of the bounding box of all the selected points
    Avoid zero size to allow inverse scaling (1/scale)
    """
    ...

def calc_rotation_vector(vertex_selection: nukescripts.geosnap3d.GeoVertexSelection, norm) -> nukemath.Vector3:
    """
    Get the rotation vector
    """
    ...

def callSnapFunc(nodeToSnap=None) -> Any:
    """
    callSnapFunc(nodeToSnap) -> None
    Call the snapping function on a node.

    The nodeToSnap parameter is optional. If it's not specified, or is None, we
    use the result of nuke.thisNode() instead.

    The node must have an Enumeration_Knob called "snapFunc" which selects the
    snapping function to call.
    """
    ...

def cameraClass(node) -> Any:
    """
    Returns the correct camera class for the 3D system in use.
    """
    ...

def cameraProjectionMatrix(cameraNode) -> Any:
    """
    Calculate the projection matrix for the camera based on its knob values.
    """
    ...

def checkAllPointCollinear(points) -> Any:
    """
    Iterates through the points the point and checks if all of them are collinear.
    The points must contain more than two points.

    @type nodeToSnap:   Iterable of Vector3
    @param nodeToSnap:  Points to check
    """
    ...

def checkForEmptyToolsetDirectories(currPath) -> Any:
    """

    """
    ...

def checkUdimValue(udim) -> Any:
    """

    """
    ...

def check_all_point_collinear(points) -> Any:
    """
    Iterates through the points the point and checks if all of them are collinear.
    The points must contain more than two points.
    @param points:  Points to check
    """
    ...

def classic3D(node) -> Any:
    """
    Checks if the node is using the classic 3D system.
    """
    ...

def clearAllCaches() -> Any:
    """
    Clears all caches. The disk cache, viewer playback cache and memory buffers.
    """
    ...

def clear_selection_recursive(group=<Root at 0x0000022E28B8A7C0>) -> Any:
    """
    Sets all nodes to unselected, including in child groups.
    """
    ...

def color_nodes() -> Any:
    """
    Set all selected nodes to be the same colour as the first selected node.
    """
    ...

def connect_selected_to_viewer(inputIndex:int) -> Any:
    """
    Connect the selected node to the given input index of the active viewer.

    This method has various outcomes determined by order of fallback:

    1. Attempt to connect the active viewer within the current DAG window
    (excludes viewers in a group with a closed group view). If no node is
    selected, only select the active viewer.

    2. If no active viewer is found, connect any viewer in the
    selected node's parent group. If there are none, create a viewer
    within the group and connect it.

    3. If no node is selected, select any viewer in nuke.lastHitGroup.
    If there are none, create a viewer within lastHitGroup and select it.

    :param inputIndex: the input index of the viewer.
    :type inputIndex: int
    """
    ...

def copy_knobs(args) -> Any:
    """

    """
    ...

def copy_stage(stage) -> Any:
    """
    Returns a copy of the given stage. This can be expensive so should be avoided where possible.
    """
    ...

def createCamera(unrealReaderNode) -> Any:
    """
    Create a camera node based on the values set in the given unreal reader node
    """
    ...

def createCurveTool() -> Any:
    """

    """
    ...

def createKronos() -> Any:
    """

    """
    ...

def createNodeLocal(node:str, knobs:list='', inpanel:bool=True) -> Node:
    """
    Create a node within the context of the last hit group.

    Wrapper method that calls nuke.createNode with the context
    of the last hit group. This allows users to click into an open group
    view and create nodes. The default last hit group is the DAG window.
    Shares the same parameters as nuke.createNode:

    :param node: Name of node class to create (e.g. 'Blur').
    :type node: str
    :param knobs: TCL list of knob name value pairs.
    :type knobs: str, optional
    :param inpanel: Open the control bin (only applies when the GUI is running), defaults to True.
    :type inpanel: bool, optional
    :return: The node created.
    :rtype: nuke.Node
    """
    ...

def createNodePreset(node, name) -> Any:
    """

    """
    ...

def createNodePresetsMenu() -> Any:
    """

    """
    ...

def createOFlow() -> Any:
    """

    """
    ...

def createPlanartracker() -> Any:
    """

    """
    ...

def createPrmanRender() -> Any:
    """

    """
    ...

def createReadNode(unrealReaderNode) -> Any:
    """
    Create a read node for the rendered output
    """
    ...

def createToolsetMenuItems(m, rootPath, fullPath, delete, allToolsetsList, isLocal) -> Any:
    """

    """
    ...

def createToolsetsMenu(toolbar) -> Any:
    """

    """
    ...

def createUVTile() -> Any:
    """

    """
    ...

def create_camera_here(className='Camera3') -> Any:
    """

    """
    ...

def create_curve() -> Any:
    """

    """
    ...

def create_matrix() -> Any:
    """

    """
    ...

def create_menu() -> Any:
    """

    """
    ...

def create_read(defaulttype='Read') -> Any:
    """
    Create a Read node for a file selected from the file browser.
    If a node is currently selected in the nodegraph and it has a 'file'
    (or failing that a 'proxy') knob, the value (if any) will be used as the default
    path for the file browser.
    """
    ...

def create_time_warp() -> Any:
    """

    """
    ...

def create_viewsplitjoin() -> Any:
    """

    """
    ...

def cut_paste_file() -> Any:
    """

    """
    ...

def declone(node) -> Any:
    """

    """
    ...

def degrees(vector) -> list:
    """

    """
    ...

def deleteNodePreset(classname, presetName) -> Any:
    """

    """
    ...

def deleteToolset(rootPath, fileName) -> Any:
    """

    """
    ...

def deleteUserNodePreset(classname, presetName) -> Any:
    """

    """
    ...

def dropData(mimeType, text) -> Any:
    """
    Handle data drops by invoking the list of callback functions until one has
    handled the event
    """
    ...

def ensure_frame_range(frames) -> Any:
    """
    If frames is not iterable (i.e it's a single number) we create an array with the single frame
    """
    ...

def executeDeferred(call, args=(), kwargs={}) -> Any:
    """

    """
    ...

def executeInMainThread(call, args=(), kwargs={}) -> Any:
    """
    Execute the callable 'call' with optional arguments 'args' and named
    arguments 'kwargs' i n Nuke's main thread and return immediately. 
    """
    ...

def executeInMainThreadWithResult(call, args=(), kwargs={}) -> Any:
    """
    Execute the callable 'call' with optional arguments 'args' and named arguments 'kwargs' in
    Nuke's main thread and wait for the result to become available. 
    """
    ...

def execute_panel(_list, exceptOnError=True) -> Any:
    """

    """
    ...

def export_nodes_as_script() -> Any:
    """

    """
    ...

def extract() -> Any:
    """
    Disconnect all arrows between selected and unselected nodes, and move selected nodes to the right.
    This function is maintained only for compatibility.  Please use nuke.extractSelected() instead.
    """
    ...

def findMaxVersionForFileName(filename) -> Any:
    """
    Helper function for finding the max version of a paticular
    script in it's current directory.
    Note that a file in the current directory will count towards the
    current version set if the string before the v number for that file
    is the same as the string before the v numebr of the current version.
    """
    ...

def findNextName(name) -> Any:
    """

    """
    ...

def findNextNodeName(name) -> Any:
    """

    """
    ...

def flipbook(command, node, framesAndViews=None) -> Any:
    """
    Runs an arbitrary command on the images output by a node. This checks
    to see if the node is a Read or Write and calls the function directly
    otherwise it creates a temporary Write, executes it, and then calls
    the command on that temporary Write, then deletes it.

    By writing your own function you can use this to launch your own
    flipbook or video-output programs.

    Specify framesAndViews as a tuple if desired, like so: ("1,5", ["main"])
    This can be useful when running without a GUI.
    """
    ...

def framecycler_this(node, start, end, incr, view) -> Any:
    """
    Run framecycler on a Read or Write node. See the flipbook command
    for how we run framecycler on *any* node.
    """
    ...

def fuzzyIsZero(value) -> Any:
    """
    Returns true if a value is very close to zero.
    """
    ...

def fuzzyVector3Add(v1, v2) -> Any:
    """
    Adds two vectors ensuring the coordinates are actually 0.0 if they are 0.0001
    of zero.
    """
    ...

def fuzzy_is_zero(value) -> Any:
    """
    Returns true if a value is very close to zero.
    """
    ...

def fuzzy_vector3_add(v1, v2) -> Any:
    """
    Adds two vectors ensuring the coordinates are actually 0.0 if they are 0.0001
    of zero.
    """
    ...

def geo_to_selection(node_to_snap:int|float, frames:list, translate_enabled, rotate_enabled, scale_enabled:int|float, animate_single_frame:int=False, stage=None=None, task=None=None) -> bool:
    """
    Translate/rotate/scale the specified node to the average position of the current vertex
    selection on the stage.

    @type node_to_snap:             nuke.Node
    @param node_to_snap:            Node to translate/rotate/scale
    @type frames:                   int or int array
    @param frames:                  The frame or array of frames to affect
    @type translate_enabled:        boolean
    @param translate_enabled:       Whether to apply the translation to the node
    @type rotate_enabled:           boolean
    @param rotate_enabled:          Whether to apply the rotation to the node
    @type scale_enabled:            boolean
    @param scale_enabled:           Whether to apply the scale to the node
    @type animate_single_frame:     boolean
    @param animate_single_frame:    If true, will set key for animation if affecting 1 frame.
                                    Always will set keys for animation if affecting multiple frames
    @type stage:                    pxr.Usd.Stage
    @param stage:                   The stage to get the selected vertex info from. If None, this
                                    method will attempt to get the stage from the active viewer.
    @type task:                     nuke.ProgressTask
    @param task:                    An optional progress task that will update as frames are processed.
    @return:                        True if this method was successful, False otherwise.
    """
    ...

def getAxisKnobPrefix() -> Any:
    """
    Determine the correct knob name prefix for the Axis knob names
    by checking the originating knob that triggered the snap menu action.
    """
    ...

def getFlipbookRenderer(flipbookDialog, flipbookToRun) -> Any:
    """

    """
    ...

def getItemDirName(d, item) -> Any:
    """

    """
    ...

def getLUTPath(flipbookAppliction, lut:str) -> Any:
    """
    Returns a path to a LUT file for the given flipbook. The contents of the file will be different for each flipbook application. Please see the relevant documentation for the specific flipbook applications.
    @param flipbook: The unique name of the flipbook
    @param lut: The unique name for the LUT, e.g. 'sRGB' and 'rec709'
    """
    ...

def getNukeUserFolder() -> Any:
    """

    """
    ...

def getSelection(selectionThreshold=0.5) -> Any:
    """

    """
    ...

def get_axis_pivot_rotate_knob(node_to_snap) -> Any:
    """
    Get the axis pivot_rotate knob
    """
    ...

def get_axis_pivot_translate_knob(node_to_snap) -> Any:
    """
    Get the axis pivot_translate knob
    """
    ...

def get_axis_rotate_knob(node_to_snap) -> Any:
    """
    Get the axis rotate knob
    """
    ...

def get_axis_scaling_knob(node_to_snap) -> Any:
    """
    Get the axis scaling knob
    """
    ...

def get_axis_translate_knob(node_to_snap) -> Any:
    """
    Get the axis translate knob
    """
    ...

def get_axis_uniform_scaling_knob(node_to_snap) -> Any:
    """
    Get the axis uniform_scale knob
    """
    ...

def get_fully_qualified_name(node:str) -> str:
    """
    Returns the full name of the node, including any parents, separated by periods.

    :param node: Node to retrieve name from.
    :type node: nuke.Node
    :return: Full name of the node, including any parents, separated by periods.
    :rtype: str
    """
    ...

def get_node_transform_matrix(node_to_snap:Node, current_frame) -> nukemath.Matrix4:
    """
    Generates the transformation matrix for a given node based on its knob
    values.

    @type node_to_snap:  nuke.Node
    @param node_to_snap: Node from which the data will be extracted to generate
                      its transformation matrix.
    @return:           The matrix containg all node transformations.
    """
    ...

def get_prim_world_rotation_zxy(prim, time) -> list:
    """
    Get xyz rotation angles in radians for the prim in world space
    assuming zxy rotation order
    """
    ...

def get_reads(method) -> Any:
    """
    Returns file names from all Read nodes.

    Options:
      file - outputs only file names
      dir  - outputs only directory names
      long - outputs the entire path
    """
    ...

def get_rotate_enabled(node, knob_name_prefix) -> Any:
    """
    Get whether rotation is enabled by the snap knob with the given prefix
    """
    ...

def get_scale_enabled(node, knob_name_prefix) -> Any:
    """
    Get whether scale is enabled by the snap knob with the given prefix
    """
    ...

def get_script_data() -> Any:
    """

    """
    ...

def get_selected_prim_path(geo_selection) -> Any:
    """
    Get the currently selected prim
    """
    ...

def get_stage_from_active_viewer(frame_range) -> Any:
    """
    Gets the stage from the active viewer with the specified frame range.
    """
    ...

def get_translate_enabled(node, knob_name_prefix) -> Any:
    """
    Get whether translation is enabled by the snap knob with the given prefix
    """
    ...

def get_vertex_selection(stage, current_frame, selection_threshold=0.5) -> Any:
    """
    Build a GeoVertexSelection from GeoVertexInfos
    """
    ...

def get_world_point_on_bbox(prim, position: str, time) -> nukemath.Vector3:
    """
    Return points inside or on the bounding box of a prim in world space
    """
    ...

def getallnodeinfo() -> Any:
    """

    """
    ...

def goofy_title() -> Any:
    """
    Returns a random message for use as an untitled script name.
    Can be assigned to nuke.untitled as a callable.
    Put a goofy_title.txt somewhere in your NUKE_PATH to customise.
    """
    ...

def goto_frame() -> Any:
    """

    """
    ...

def groupmake() -> Any:
    """
    Builds a group from the current node selection.
    This function is only maintained for backwards compatibility.
    Please use nuke.makeGroup() instead.
    """
    ...

def humanReadable(numBytes) -> Any:
    """
    Returns a string containing the number of bytes and the ISO/IEC units used.
    """
    ...

def import_boujou() -> Any:
    """
    Nuke 5.0 Py import_boujou. Demonstrates the use of addKnob.

    Function called from the "import Boujou camera track" user knob of a
    Boujou Camera gizmo.

    read data from a Boujou text file:
    format is: FRAME TX TY TZ RX RY RZ VFOV
    this version will read fewer columns

    modified by Frank Rüter June 30th 2006 to work with Nuke 4.5

    Instead of writing out an obj like the old version this one creates
    lowres cylinders for each point found in your boujou export. Those
    are stuffed into a group which is hooked up to a render node along
    with the resulting camera.  It has size, colour and render
    parameters to control those proxies.  Keep in mind that there is a
    limit for scene nodes of 1000 inputs so try to keep your point
    export from Boujou below that ;).
    """
    ...

def import_script() -> Any:
    """

    """
    ...

def infoviewer() -> Any:
    """

    """
    ...

def isAudioFilename(filename) -> Any:
    """

    """
    ...

def isDeepFilename(filename) -> Any:
    """

    """
    ...

def isSupported3DFilename(filename) -> Any:
    """

    """
    ...

def isSupportedSplatFilename(filename) -> Any:
    """

    """
    ...

def isUnsupported3DFilename(filename) -> Any:
    """

    """
    ...

def leastSignificantAxis(vector) -> Any:
    """
    Given a Vector3, returns the least significant axis position, being x, y and
    z 0, 1 and 2 respectively.
    @type vector: _nukemath.Vector3
    @param vector: a Vector3
    @return the position of the least significant component of the vector.
    """
    ...

def least_significant_axis(vector) -> Any:
    """
    Given a Vector3, returns the least significant axis position, being x, y and
    z 0, 1 and 2 respectively.
    @type vector: _nukemath.Vector3
    @param vector: a Vector3
    @return the position of the least significant component of the vector.
    """
    ...

def load_all_plugins() -> Any:
    """
    Scan all of Nuke's plugin load paths and attempt to load any .dylib, .so, or .dll
    files as a plugin, skipping any files listed in PLUGINS_FILTER.
    """
    ...

def makeBlinkscriptEditorKnob() -> Any:
    """

    """
    ...

def makeParticleBlinkscriptEditorKnob() -> Any:
    """

    """
    ...

def makeScriptEditorKnob(language='blink') -> Any:
    """

    """
    ...

def need_stage_copy(frame_range, task=None) -> Any:
    """
    This method will either return true if a copy of the stage is needed, false otherwise.
    Currently, updating the task progress can cause recomposition of the stage from the viewer if changes
    have been made. We need a copy of the stage to ensure this wont change during the calculation.
    """
    ...

def nodeIsInside(node, backdropNode) -> bool:
    """
    Checks whether the node geometry is inside backdropNode

    :return: `True` if it is, `False` otherwise
    :rtype: bool
    """
    ...

def node_copypaste() -> Any:
    """

    """
    ...

def node_delete(popupOnError=False) -> Any:
    """

    """
    ...

def on_snap_knob(origin_knob:int|float, command:str) -> Any:
    """
    Called by the snap knobs to perform a pivot_to_selection/pivot_to_bbox/geo_to_selection operation.

    @type origin_knob:  nuke.Knob
    @param origin_knob: Knob that was used to start this operation. This is used to determine
                        the operation to perform as well as finding the parameters for the
                        operation from other related snap knobs on the node.
    @type command:      str
    @param command:     An additional command string currently used by the pivot_to_bbox operation
                        specifying the side of the bounding box to snap to. This must be one of:
                        Center/Top/Bottom/Left/Right/Front/Back if pivot_to_bbox operation, otherwise
                        this parameter is ignored.
    """
    ...

def parseUdimFile(f) -> Any:
    """
    Parsing a filename string in search of the udim number.
    The function returns the udim number, and None if it is not able to decode the udim value.

    The udim value is a unique number that defines the tile coordinate.
    If u,v are the real tile coordinates the equivalent udim number is calculated with the following formula:
    udim = 1001 + u + 10 * v    (Note: u >=0 && u < 10 && udim > 1000 && udim < 2000)

    Redefine this function if the parsing function is not appropriate with your filename syntax.
    """
    ...

def pivot_to_bbox(node_to_snap:Optional[Node] = None, frames:list, rotate_enabled, command, animate_single_frame:int=False, stage=None=None, task=None=None) -> bool:
    """
    Translate and optionally rotate the specified node's Pivot Point to a chosen point on the
    currently selected prim's bounding box.

    @type node_to_snap:             nuke.Node
    @param node_to_snap:            Node to translate and optionally rotate
    @type frames:                   int or int array
    @param frames:                  The frame or array of frames to affect
    @type rotate_enabled:           boolean
    @param rotate_enabled:          Whether to apply the rotation to the node
    @type command:                  str
    @param command:                 The side of the bounding box to snap to. This must be one of:
                                    Center/Top/Bottom/Left/Right/Front/Back
    @type animate_single_frame:     boolean
    @param animate_single_frame:    If true, will set key for animation if affecting 1 frame.
                                    Always will set keys for animation if affecting multiple frames
    @type stage:                    pxr.Usd.Stage
    @param stage:                   The stage to get the selected prim from. If None, this
                                    method will attempt to get the stage from the active viewer.
    @type task:                     nuke.ProgressTask
    @param task:                    An optional progress task that will update as frames are processed.
    @return:                        True if this method was successful, False otherwise.
    """
    ...

def pivot_to_selection(node_to_snap:Node, frames:list, translate_enabled, rotate_enabled, animate_single_frame:int=False, stage=None=None, task=None=None) -> bool:
    """
    Translate and/or rotate the specified node's Pivot Point to the average position/rotation of the
    current vertex selection on the stage.

    @type node_to_snap:             nuke.Node
    @param node_to_snap:            Node to translate/rotate
    @type frames:                   int or int array
    @param frames:                  The frame or array of frames to affect
    @type translate_enabled:        boolean
    @param translate_enabled:       Whether to apply the translation to the node
    @type rotate_enabled:           boolean
    @param rotate_enabled:          Whether to apply the rotation to the node
    @type animate_single_frame:     boolean
    @param animate_single_frame:    If true, will set key for animation if affecting 1 frame.
                                    Always will set keys for animation if affecting multiple frames
    @type stage:                    pxr.Usd.Stage
    @param stage:                   The stage to get the selected vertex info from. If None, this
                                    method will attempt to get the stage from the active viewer.
    @type task:                     nuke.ProgressTask
    @param task:                    An optional progress task that will update as frames are processed.
    @return:                        True if this method was successful, False otherwise.
    """
    ...

def planeRotation(tri:list, norm=None) -> int|float:
    """
    Calculate the rotations around the X, Y and Z axes that will align a plane
    perpendicular to the Z axis with the given triangle.

    @param tri: A list or tuple of 3 _nukemath.Vector3 objects. The 3 points must
     describe the plane (i.e. they must not be collinear).
    @return: A _nukemath.Vector3 object where the x coordinate is the angle of
     rotation around the x axis and so on.
    @raise ValueError: if the three points are collinear.
    """
    ...

def plane_rotation(tri:list, norm=None) -> nukemath.Vector3:
    """
    Calculate the rotations around the X, Y and Z axes in radians that will align a plane
    perpendicular to the Z axis with the given triangle.

    @param tri: A list or tuple of 3 _nukemath.Vector3 objects. The 3 points must
    describe the plane (i.e. they must not be collinear).
    @return: A _nukemath.Vector3 object where the x coordinate is the angle of
    rotation around the x axis and so on in radians.
    @raise ValueError: if the three points are collinear.
    """
    ...

def populatePresetsMenu(nodeName, className) -> Any:
    """

    """
    ...

def populateToolsetsMenu(m, delete) -> Any:
    """

    """
    ...

def precomp_copyToGroup(precomp) -> Any:
    """

    """
    ...

def precomp_open(precomp) -> Any:
    """

    """
    ...

def precomp_render(precomp) -> Any:
    """

    """
    ...

def precomp_selected() -> Any:
    """

    """
    ...

def print_callback_info(verbose=False, callbackTypes=None) -> Any:
    """
    Returns a list of all currently active callbacks, with the following optional
    arguments:
        verbose=False      : prints the documentation as well as the callback
        callbackTypes=None : limit the callback info to a particular callback
                             type (e.g. ['OnCreates'])
    """
    ...

def processPresetFile(location) -> Any:
    """

    """
    ...

def projectPoint(camera:str=None, point:list=None) -> Any:
    """
    projectPoint(camera, point) -> nuke.math.Vector2

    Project the given 3D point through the camera to get 2D pixel coordinates.

    @param camera: The Camera node or name of the Camera node to use for projecting
                   the point.
    @param point: A nuke.math.Vector3 or of list/tuple of three float values
                  representing the 3D point.
    @raise ValueError: If camera or point is invalid.
    """
    ...

def projectPoints(camera:str=None, points:list=None) -> Any:
    """
    projectPoint(camera, points) -> list of nuke.math.Vector2

    Project the given 3D point through the camera to get 2D pixel coordinates.

    @param camera: The Camera node or name of the Camera node to use for projecting
                   the point.
    @param points: A list or tuple of either nuke.math.Vector3 or of list/tuples of
                   three float values representing the 3D points.
    @raise ValueError: If camera or point is invalid.
    """
    ...

def projectSelectedPoints(cameraName:Optional[str] = None='Camera1') -> Any:
    """
    projectSelectedPoints(cameraName='Camera1') -> iterator yielding nuke.math.Vector2

    Using the specified camera, project all of the selected points into 2D pixel
    coordinates and return their locations.

    @param cameraName: Optional name of the Camera node to use for projecting the
                       points. If omitted, will look for a node called Camera1.
    """
    ...

def radians(vector) -> list:
    """

    """
    ...

def refreshToolsetsMenu() -> Any:
    """

    """
    ...

def register(flipbookApplication) -> Any:
    """
    Register a flipbook. Convenience function that simple calls register() on the FlipbookFactory.
    """
    ...

def registerLUTPath(flipbookApplication, lut:str, path:str) -> Any:
    """
    Register a LUT for a specific flipbook. The path should refer to a file that contains the LUT for the given flipbook identified by the name in flipbookApplication. It is up to the flipbook subimplementation to actually use this file and the format may vary.
    @param flipbook: The unique name of the flipbook
    @param lut: The unique name for the LUT, e.g. 'sRGB' and 'rec709'
    @param path: Location of the flipbook specific file.
    """
    ...

def registerPanel(id, command) -> Any:
    """

    """
    ...

def registerWidgetAsPanel(widget, name, id, create=False) -> Any:
    """
    registerWidgetAsPanel(widget, name, id, create) -> PythonPanel

    Wraps and registers a widget to be used in a Nuke panel.

    widget - should be a string of the class for the widget
    name - is is the name as it will appear on the Pane menu
    id - should the the unique ID for this widget panel
    create - if this is set to true a new NukePanel will be returned that wraps this widget

    Example ( using PySide6 )

    import nuke
    from PySide6 import QtCore, QtWidgets
    from nukescripts import panels

    class NukeTestWindow( QtWidgets.QWidget ):
      def __init__(self, parent=None):
        QtWidgets.QWidget.__init__(self, parent)
        self.setLayout( QtWidgets.QVBoxLayout() )

        self.myTable = QtWidgets.QTableWidget()
        headers = ['Date', 'Files', 'Size', 'Path' ]
        self.myTable.setColumnCount( len( headers ) )
        self.myTable.setHorizontalHeaderLabels( headers )
        self.layout().addWidget( self.myTable )

    nukescripts.registerWidgetAsPanel('NukeTestWindow', 'NukeTestWindow', 'uk.co.thefoundry.NukeTestWindow' )
    """
    ...

def remove_inputs() -> Any:
    """

    """
    ...

def render_panel(_list, exceptOnError=True, allowFrameServer=True) -> Any:
    """

    """
    ...

def replaceHashes(filename) -> Any:
    """
    replaceHashes(filename) -> string
    Replace any sequences of 1 or more hash marks (#) with a printf-style %0nd specifier.
    """
    ...

def restorePanel(id) -> Any:
    """

    """
    ...

def rotateMatrixXYZ(rotations) -> nukemath.Matrix4:
    """
    Generates a rotation XYZ matrix from the input vector.

    @type rotations:  _nukemath.Vector3
    @param rotations: Vector that will be used generate the rotate matrix.
    @return:          The rotate matrix.
    """
    ...

def rotateMatrixZXY(rotations) -> nukemath.Matrix4:
    """
    Generates a rotation ZXY matrix from the input vector.

    @type rotations:  _nukemath.Vector3
    @param rotations: Vector that will be used generate the rotate matrix.
    @return:          The rotate matrix.
    """
    ...

def rotatePivotSelectionToPoints(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def rotatePivotToPoints(nodeToSnap:Node) -> Any:
    """
    Rotate the specified node's Pivot Point to the average of the current vertex
    selection normals in the active viewer. The nodeToSnap must contain
    'translate', 'rotate', 'pivot_translate' and 'pivot_rotate' knobs, the
    transform order must be 'SRT' and the rotation order must be 'ZXY'.

    @type nodeToSnap:   nuke.Node
    @param nodeToSnap:  Node to translate its Pivot Point
    """
    ...

def rotatePivotToPointsVerified(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def rotateToPointsVerified(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def rotate_geo_to_points_verified(node_to_snap, vertex_selection: nukescripts.geosnap3d.GeoVertexSelection, adjust_selection_only, animate_enabled=False, current_frame=None) -> Any:
    """
    Rotate the geometry to the vertex selection (does not check for required conditions)
    """
    ...

def rotate_matrix_xyz(rotations) -> nukemath.Matrix4:
    """
    Generates a rotation XYZ matrix from the input vector.

    @type rotations:  _nukemath.Vector3
    @param rotations: Vector that will be used generate the rotate matrix.
    @return:          The rotate matrix.
    """
    ...

def rotate_matrix_zxy(rotations) -> nukemath.Matrix4:
    """
    Generates a rotation ZXY matrix from the input vector.

    @type rotations:  _nukemath.Vector3
    @param rotations: Vector that will be used generate the rotate matrix.
    @return:          The rotate matrix.
    """
    ...

def rotate_pivot_to_angles_verified(node_to_snap, pivot_rotate: nukemath.Vector3, animate_enabled, current_frame) -> Any:
    """
    Rotate the pivot to rotation angles without affecting the geometry's position
    """
    ...

def rotate_pivot_to_points_verified(node_to_snap, vertex_selection: nukescripts.geosnap3d.GeoVertexSelection, animate_enabled, current_frame) -> Any:
    """
    Rotate the pivot to the vertex selection without affecting the geometry's position
    """
    ...

def saveNodePresets() -> Any:
    """

    """
    ...

def scaleToPointsVerified(nodeToScale, vertexSelection) -> Any:
    """

    """
    ...

def scale_geo_to_points_verified(node_to_snap, vertex_selection: nukescripts.geosnap3d.GeoVertexSelection, animate_enabled=False, current_frame=None) -> Any:
    """
    Scale the geometry to the vertex selection (does not check for required conditions)
    """
    ...

def scalingMatrix(scalings) -> nukemath.Matrix4:
    """
    Generates a scaling matrix from the input vector.

    @type scalings:  _nukemath.Vector3
    @param scalings: Vector that will be used generate the scaling matrix.
    @return:         The scaling matrix.
    """
    ...

def scaling_matrix(scalings) -> nukemath.Matrix4:
    """
    Generates a scaling matrix from the input vector.

    @type scalings:  _nukemath.Vector3
    @param scalings: Vector that will be used generate the scaling matrix.
    @return:         The scaling matrix.
    """
    ...

def script_and_write_nodes_version_up() -> Any:
    """

    """
    ...

def script_command(default_cmd) -> Any:
    """

    """
    ...

def script_data() -> Any:
    """

    """
    ...

def script_directory() -> Any:
    """

    """
    ...

def script_version_up() -> Any:
    """
    Increments the versioning in the script name and the path of the timeline
    write nodes, then saves the new version. 
    """
    ...

def search_replace() -> Any:
    """
    Search/Replace in Reads and Writes. 
    """
    ...

def select_by_name() -> Any:
    """
    Menu command to select nodes by a glob-pattern name.
    This function is only maintained for backwards compatibility.
    Please use nuke.selectPattern() instead.
    """
    ...

def select_similar(_type) -> Any:
    """
    Included only for compatibility.  Use nuke.selectSimilar().
    """
    ...

def selectedPoints(selectionThreshold=0.5) -> Any:
    """
    selectedPoints(selectionThreshold) -> iterator

    Return an iterator which yields the position of every point currently
    selected in the Viewer in turn.

    The selectionThreshold parameter is used when working with a soft selection.
    Only points with a selection level >= the selection threshold will be
    returned by this function.
    """
    ...

def selectedVertexInfos(selectionThreshold=0.5) -> Any:
    """
    selectedVertexInfos(selectionThreshold) -> iterator

    Return an iterator which yields a tuple of the index and position of each
    point currently selected in the Viewer in turn.

    The selectionThreshold parameter is used when working with a soft selection.
    Only points with a selection level >= the selection threshold will be
    returned by this function.
    """
    ...

def selected_vertex_infos(stage, current_frame, selection_threshold=0.5) -> Any:
    """
    selectedVertexInfos(selectionThreshold) -> iterator

    Return an iterator which yields a tuple of the index and position of each
    point currently selected in the Viewer in turn.

    The selectionThreshold parameter is used when working with a soft selection.
    Only points with a selection level >= the selection threshold will be
    returned by this function.
    """
    ...

def setFlipbookDefaultOption(name, value) -> Any:
    """
    Set a particular option to the given value. The type of the value differs per option, giving the wrong value may result in exceptions. The options are read every time the dialog is opened, though not every knob in the dialog has it's value stored.
    """
    ...

def setRenderDialogDefaultOption(name, value) -> Any:
    """
    Set a particular option to the given value. The type of the value differs per option, giving the wrong value may result in exceptions. The options are read every time the dialog is opened, though not every knob in the dialog has it's value stored.
    """
    ...

def set_fileknob_version(knob, version) -> Any:
    """
    Sets version of the filename knob to the passed in version.
    Throws with ValueError if fileKnob has no version.
    """
    ...

def setupPyOpenGL() -> Any:
    """
    Configure PyOpenGL for use with Nuke.

    On most platforms this has no effect, however, on MacOS it is necessary
    to call this method before importing OpenGL.platform in order to ensure
    PyOpenGL uses FoundryGL rather than the system OpenGL libraries.
    """
    ...

def setup_toolbars() -> Any:
    """

    """
    ...

def should_animate(num_of_frames_to_affect, animate_single_frame) -> Any:
    """
    Returns whether we need to animate the knob by checking how many frames we are going to affect and
    whether we want to animate even if only a single frame will be affected.
    """
    ...

def showExecuteDialog(nodesToExecute, exceptOnError=True) -> Any:
    """
    Present a dialog that executes the given list of nodes.
    """
    ...

def showFlipbookDialog(node, takeNodeSettings=False) -> Any:
    """
    Present a dialog that flipbooks the given node.
    """
    ...

def showFlipbookDialogForSelected() -> Any:
    """
    Present a dialog that flipbooks the currently selected node.
    """
    ...

def showRenderDialog(nodesToRender, exceptOnError=True, allowFrameServer=True) -> Any:
    """
    Present a dialog that renders the given list of nodes.
    """
    ...

def showReportDialog() -> Any:
    """
    Creates a tree containing memory information from tracked allocations.
    """
    ...

def showViewerCaptureDialog(node) -> Any:
    """

    """
    ...

def showname() -> Any:
    """
    Shows the current script path and, if the selected node is a Read or Write node, the filename from it.
    """
    ...

def splitInSequence(f) -> Any:
    """

    """
    ...

def start(url) -> Any:
    """
    Open a URL or file.
    """
    ...

def swapAB(n) -> Any:
    """
    Swaps the first two inputs of a node.
    """
    ...

def timeline_write_version_set(version) -> Any:
    """
    Sets the version number in the file path of the 'timeline' write node
    """
    ...

def toggle(knob) -> Any:
    """
    "Inverts" some flags on the selected nodes.

    What this really does is set all of them to the same value, by finding the
    majority value and using the inverse of that.
    """
    ...

def toolbar_sticky_note() -> Any:
    """

    """
    ...

def trackerlinkingdialog(groupContext) -> Any:
    """

    """
    ...

def trackerlinkingdialogexpressionx() -> Any:
    """

    """
    ...

def trackerlinkingdialogexpressiony() -> Any:
    """

    """
    ...

def transformMatrix(nodeToSnap:Node) -> nukemath.Matrix4:
    """
    Generates the transformation matrix for a given node based on its knob
    values.

    @type nodeToSnap:  nuke.Node
    @param nodeToSnap: Node from which the data will be extracted to generate
                       its transformation matrix.
    @return:           The matrix containg all node transformations.
    """
    ...

def translateMatrix(translations) -> nukemath.Matrix4:
    """
    Generates a translation matrix from the input vector.

    @type translations:   _nukemath.Vector3
    @param translations:  Vector that will be used generate the translation
    matrix.
    @return:              The translate matrix.
    """
    ...

def translatePivotSelectionToPoints(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translatePivotToPoints(nodeToSnap:Node) -> Any:
    """
    Translate the specified node's Pivot Point to the average position of the
    current vertex selection in the active viewer. The nodeToSnap must contain
    'translate', 'rotate' and 'pivot_translate' knobs, the transform order must
    be 'SRT' and the rotation order must be 'ZXY'.

    @type nodeToSnap:   nuke.Node
    @param nodeToSnap:  Node to translate its Pivot Point
    """
    ...

def translatePivotToPointsVerified(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translateRotatePivot(nodeToSnap:Node, translate:int|float, rotate) -> tuple:
    """
    Pivot translation and rotation must keep the object stationary and in
    order to do that compensation values must be placed in the geometry translate
    and rotate.

    @type nodeToSnap:   nuke.Node
    @param nodeToSnap:  Node to translate and rotate
    @type translate:    _nukemath.Vector3
    @param translate:   Target position for the pivot point.
    @type rotate:       _nukemath.Vector3
    @param rotate:      Target rotation for the pivot point.
    @return:            A tuple with the new geometry translation and rotation
                        respectively (_nukemath.Vector3, _nukemath.Vector3).
    """
    ...

def translateRotatePivotSelectionToPoints(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translateRotatePivotToPoints(nodeToSnap:Node) -> Any:
    """
    Translate the specified node's Pivot Point to the average position of the
    current vertex selection and rotate the pivot to align Z to match the average
    normals in the active viewer. The nodeToSnap must contain 'translate',
    'rotate', 'pivot_translate', 'pivot_rotate' and 'pivot_translate' knobs,
    the transform order must be 'SRT' and the rotation order must be 'ZXY'.

    @type nodeToSnap:   nuke.Node
    @param nodeToSnap:  Node to translate its Pivot Point
    """
    ...

def translateRotatePivotToPointsVerified(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translateRotateScaleSelectionToPoints(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translateRotateScaleThisNodeToPoints() -> Any:
    """

    """
    ...

def translateRotateScaleToPoints(nodeToSnap:int|float) -> Any:
    """
    Translate the specified node to the average position of the current vertex selection in the active viewer,
    rotate to the orientation of the (mean squares) best fit plane for the selection
    and scale to the extents of the selection.
    The nodeToSnap must contain 'translate', 'rotate' and 'scale' knobs, the transform order must be 'SRT' and
    the rotation order must be 'ZXY'.

    @type nodeToSnap:   nuke.Node
    @param nodeToSnap:  Node to translate, rotate and scale
    """
    ...

def translateRotateScaleToPointsVerified(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translateRotateSelectionToPoints(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translateRotateThisNodeToPoints() -> Any:
    """

    """
    ...

def translateRotateToPoints(nodeToSnap:Node) -> Any:
    """
    Translate the specified node to the average position of the current vertex selection in the active viewer
    and rotate to the orientation of the (mean squares) best fit plane for the selection.
    The nodeToSnap must contain 'translate' and 'rotate' knobs, the transform order must be 'SRT' and the
    rotation order must be 'ZXY'.

    @type nodeToSnap:   nuke.Node
    @param nodeToSnap:  Node to translate and rotate
    """
    ...

def translateRotateToPointsVerified(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translateSelectionToPoints(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translateThisNodeToPoints() -> Any:
    """

    """
    ...

def translateToPoints(nodeToSnap:Node) -> Any:
    """
    Translate the specified node to the average position of the current vertex selection in the active viewer.
    The nodeToSnap must contain a 'translate' knob and the transform order must be 'SRT'.

    @type nodeToSnap:   nuke.Node
    @param nodeToSnap:  Node to translate
    """
    ...

def translateToPointsVerified(nodeToSnap, vertexSelection) -> Any:
    """

    """
    ...

def translate_geo_to_points_verified(node_to_snap, vertex_selection: nukescripts.geosnap3d.GeoVertexSelection, adjust_selection_only, animate_enabled=False, current_frame=None) -> Any:
    """
    Translate the geometry to the vertex selection (does not check for required conditions)
    """
    ...

def translate_matrix(translations) -> nukemath.Matrix4:
    """
    Generates a translation matrix from the input vector.

    @type translations:   _nukemath.Vector3
    @param translations:  Vector that will be used generate the translation
    matrix.
    @return:              The translate matrix.
    """
    ...

def translate_pivot_to_points_verified(node_to_snap, vertex_selection: nukescripts.geosnap3d.GeoVertexSelection, animate_enabled, current_frame) -> Any:
    """
    Translate the pivot to the vertex selection without affecting the geometry's position
    """
    ...

def translate_pivot_to_world_pos_verified(node_to_snap, world_position, animate_enabled, current_frame) -> Any:
    """
    Translate the pivot to world position without affecting the geometry's position
    """
    ...

def translate_rotate_pivot(node_to_snap:Node, translate:int|float, rotate, current_frame) -> tuple:
    """
    Pivot translation and rotation must keep the object stationary and in
    order to do that compensation values must be placed in the geometry translate
    and rotate.

    @type node_to_snap:   nuke.Node
    @param node_to_snap:  Node to translate and rotate
    @type translate:    _nukemath.Vector3
    @param translate:   Target position for the pivot point.
    @type rotate:       _nukemath.Vector3
    @param rotate:      Target rotation for the pivot point.
    @return:            A tuple with the new geometry translation and rotation
                        respectively (_nukemath.Vector3, _nukemath.Vector3).
    """
    ...

def transpose(m) -> Any:
    """

    """
    ...

def transpose_matrix3(m) -> Any:
    """
    Transpose Matrix3 in place
    """
    ...

def traversePluginPaths(m, delete, allToolsetsList, isLocal) -> Any:
    """

    """
    ...

def udimStr(s, label) -> Any:
    """

    """
    ...

def udim_group(nodes) -> Any:
    """

    """
    ...

def udim_import(udim_parsing_func:str=<function parseUdimFile at 0x0000022E296EFA60>, udim_column_label:str='UDIM') -> None:
    """
    Imports a sequence of UDIM files and creates the node material tree needed.
        This function simplifies the process of importing textures. It generates a tree of nodes which
        adjusts the texture coordinates at rendering time for a model containing multiple texture tiles.
        In general a tile texture coordinate can be expressed with a single value(UDIM) or with a tuple(ST or UV).
        The udim_import function can decode a UDIM number from a filename.
        To determine the tile coordinate encoding for a generic filename convention, the udim_import script can use an
        external parsing function.

        The redefined parsing function needs to decode a filename string and return the udim or the u,v tile coordinate
        as an integer or tuple of integers. It should return None if the tile coordinate id can not be determined.

    @param udim_parsing_func:   The parsing function. This parses a filename string and returns a tile id.
    @param udim_column_label:   The name of the column in the dialog box used to show the tile id.
    @return:                    None
    """
    ...

def unregisterPanel(id, command) -> Any:
    """

    """
    ...

def update_plugin_menu(menuname) -> Any:
    """

    """
    ...

def uv2udim(uv) -> Any:
    """

    """
    ...

def verifyNodeOrder(node, knobName, orderName) -> Any:
    """

    """
    ...

def verifyNodeToSnap(nodeToSnap, knobList) -> Any:
    """

    """
    ...

def verifyVertexSelection(vertexSelection, minLen) -> Any:
    """

    """
    ...

def verify_node_order(node, knob_name, order_name) -> Any:
    """
    Verify the transform/rotation order
    """
    ...

def verify_node_to_snap(node_to_snap, knob_list) -> Any:
    """
    Check knobs exist and current transform/rotation order is supported
    """
    ...

def verify_vertex_selection_for_rotation(vertex_selection: nukescripts.geosnap3d.GeoVertexSelection) -> Any:
    """
    GeoSelection should have at least 3 selected vertices for rotation
    """
    ...

def verify_vertex_selection_not_empty(vertex_selection: nukescripts.geosnap3d.GeoVertexSelection) -> Any:
    """
    GeoSelection should have at least 1 selected vertex.
    """
    ...

def version_down() -> Any:
    """
    All new version_down that uses the version_get/set functions.
    This script takes the render version up one in selected iread/writes.
    """
    ...

def version_get(string, prefix, suffix=None) -> Any:
    """
    Extract version information from filenames used by DD (and Weta, apparently)
    These are _v# or /v# or .v# where v is a prefix string, in our case
    we use "v" for render version and "c" for camera track version.
    See the version.py and camera.py plugins for usage.
    """
    ...

def version_latest() -> Any:
    """
    Like version_up, but only goes up to the highest numbered version
    that exists.

    Works on all selected Read nodes, or all Read nodes if nothing is
    selected.

    Does not modify Write nodes.
    """
    ...

def version_set(string, prefix, oldintval, newintval) -> Any:
    """
    Changes version information from filenames used by DD (and Weta, apparently)
    These are _v# or /v# or .v# where v is a prefix string, in our case
    we use "v" for render version and "c" for camera track version.
    See the version.py and camera.py plugins for usage.
    """
    ...

def version_up() -> Any:
    """
    All new version_up that uses the version_get/set functions.
    This script takes the render version up one in selected iread/writes.
    """
    ...
