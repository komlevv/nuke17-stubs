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

class Group(Node):
    """

    """
    def __repr__(self, ) -> Any:
        """
        Return repr(self).
        """
        ...
    def __str__(self, ) -> Any:
        """
        Return str(self).
        """
        ...
    def __len__(self, ) -> Any:
        """
        Return len(self).
        """
        ...
    def __getitem__(self, key, ) -> Any:
        """
        Return self[key].
        """
        ...
    def nodes(self,) -> list:
        """
        self.nodes() -> List of nodes
        List of nodes in group.
        @return: List of nodes
        """
        ...
    def numNodes(self,) -> int|float:
        """
        self.numNodes() -> Number of nodes
        Number of nodes in group.
        @return: Number of nodes
        """
        ...
    def node(self, s:str) -> str:
        """
        self.node(s) -> Node with name s or None.
        Locate a node by name.
        @param s: A string.
        @return: Node with name s or None.
        """
        ...
    def findNode(self, name) -> str:
        """
        self.findNode(name) -> Node
        Find the first node who's local name matches string 'name', including any clones.
        Assumes the string contains only the node's local name, not the full path of the node which may contain parents or expressions.@param s: A string.
        @return: Node with local name matching string 'name', or None if not found.
        """
        ...
    def run(self, callable:Callable) -> Callable:
        """
        self.run(callable) -> Result of callable.
        Execute in the context of node. All names are evaluated relative to this object.
        @param callable: callable to execute.
        @return: Result of callable.
        """
        ...
    def begin(self,) -> Group:
        """
        self.begin() -> Group.
        All python code that follows will be executed in the context of node. All names are evaluated relative to this object. Must be paired with end.
        @return: Group.
        """
        ...
    def end(self,) -> None:
        """
        self.end() -> None.
        All python code that follows will no longer be executed in the context of node. Must be paired with begin.
        @return: None.
        """
        ...
    def output(self,) -> Union[Node, None]:
        """
        self.output() -> Node or None.
        Return output node of group.
        @return: Node or None.
        """
        ...
    def selectedNode(self,) -> Union[Node, None]:
        """
        self.selectedNode() -> Node or None.
        Returns the node the user is most likely thinking about. This is the last node the user clicked on, if it is selected.  Otherwise it is an 'output' (one with no selected outputs) of the set of selected nodes. If no nodes are selected then None is returned.
        @return: Node or None.
        """
        ...
    def selectedNodes(self,) -> Union[Node, None]:
        """
        self.selectedNodes() -> Node or None.
        Selected nodes.
        @return: Node or None.
        """
        ...
    def connectSelectedNodes(self,backward, inputA) -> None:
        """
        self.connectSelectedNodes(backward, inputA) -> None.
        Connect the selected nodes.
        @param backward.
        @param inputA.
        @return: None.
        """
        ...
    def splaySelectedNodes(self,backward, inputA) -> None:
        """
        self.splaySelectedNodes(backward, inputA) -> None.
        Splay the selected nodes.
        @param backward.
        @param inputA.
        @return: None.
        """
        ...
    def expand(self,) -> None:
        """
        self.expand() -> None.
        Moves all nodes from the group node into its parent group, maintaining node input
        and output connections, and deletes the group.
        Returns the nodes that were moved, which will also be selected.
        @return: None.
        """
        ...
    def __enter__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def __exit__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def __reduce_ex__(self,*args: Any, **kwargs: Any) -> Any:
        """
        Helper for pickle.
        """
        ...
    def subgraphLocked(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    Class: Any = None
    addCallback: Any = None
    addKnob: Any = None
    allKnobs: Any = None
    autoplace: Any = None
    baseNode: Any = None
    bbox: Any = None
    canSetInput: Any = None
    channels: Any = None
    clearCallbacks: Any = None
    clearCustomIcon: Any = None
    cloneInstanceIndex: Any = None
    cloneInstanceNode: Any = None
    cloneInstances: Any = None
    clones: Any = None
    connectInput: Any = None
    deepSample: Any = None
    deepSampleCount: Any = None
    dependencies: Any = None
    dependent: Any = None
    error: Any = None
    executePythonCallback: Any = None
    fileDependencies: Any = None
    firstFrame: Any = None
    forceUpdateLocalization: Any = None
    forceValidate: Any = None
    format: Any = None
    frameRange: Any = None
    fullName: Any = None
    getLink: Any = None
    getNumKnobs: Any = None
    getStage: Any = None
    getTab: Any = None
    hasError: Any = None
    height: Any = None
    help: Any = None
    helpUrl: Any = None
    hideControlPanel: Any = None
    input: Any = None
    inputs: Any = None
    isClone: Any = None
    isCloneable: Any = None
    isLinked: Any = None
    isLocalizationOutdated: Any = None
    isLocalized: Any = None
    isSelected: Any = None
    knob: Any = None
    knobs: Any = None
    lastFrame: Any = None
    linkableKnobs: Any = None
    localizationProgress: Any = None
    lock: Any = None
    locked: Any = None
    maxInputs: Any = None
    maxOutputs: Any = None
    maximumInputs: Any = None
    maximumOutputs: Any = None
    metadata: Any = None
    minInputs: Any = None
    minimumInputs: Any = None
    name: Any = None
    numKnobs: Any = None
    opHashes: Any = None
    optionalInput: Any = None
    overrideKnob: Any = None
    parent: Any = None
    performanceInfo: Any = None
    pixelAspect: Any = None
    proxy: Any = None
    readKnobs: Any = None
    redraw: Any = None
    removeCallback: Any = None
    removeKnob: Any = None
    removeOverrideKnob: Any = None
    resetKnobsToDefault: Any = None
    rootNode: Any = None
    running: Any = None
    sample: Any = None
    screenHeight: Any = None
    screenWidth: Any = None
    selectOnly: Any = None
    setCustomIcon: Any = None
    setInput: Any = None
    setName: Any = None
    setSelected: Any = None
    setTab: Any = None
    setXYpos: Any = None
    setXpos: Any = None
    setYpos: Any = None
    showControlPanel: Any = None
    showInfo: Any = None
    shown: Any = None
    treeHasError: Any = None
    unlink: Any = None
    unlock: Any = None
    upstreamFrameRange: Any = None
    width: Any = None
    writeKnobs: Any = None
    xpos: Any = None
    ypos: Any = None
