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

class LiveGroup(Precomp):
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
    def makeLocal(self,) -> Any:
        """
        makeLocal() -> None
        Puts the LiveGroup into "local" state.
        WARNING: This function is deprecated. Use makeEditable() instead.
        """
        ...
    def isLocal(self,) -> Any:
        """
        isLocal() -> bool
        Checks if the LiveGroup is local.WARNING: This function is deprecated. Use published() instead.
        """
        ...
    def makeEditable(self,) -> Any:
        """
        makeEditable() -> None
        Puts the LiveGroup into "editable" state.
        """
        ...
    def published(self,) -> Any:
        """
        published() -> bool
        Returns True if the LiveGroup is published.
        """
        ...
    def publishLiveGroup(self, file:Optional[str] = None) -> bool:
        """
        publishLiveGroup(file) -> bool

        Writes a LiveGroup to a file.

        :param file: (optional) The path to which we want to publish this LiveGroup. If None then write to the path currently defined by the file knob. If the file specified by this param already exists, Nuke will attempt to over write it without a warning. Otherwise a new file will be created.

        :return: bool. True if successful, else, False.
        """
        ...
    def applyOverride(self,) -> Any:
        """
        applyOverride() -> bool
        This function only affects link knobs that are placed on a LiveGroup type node. It replaces the value of the linked knob in the live group with the value set in the LiveGroup node.
        """
        ...
    def revertOverride(self,) -> Any:
        """
        revertOverride() -> bool
        This function only affects link knobs that are placed on a LiveGroup type node. When called the LinkKnob will revert to the linked knob value and will follow it after reloads.
        """
        ...
    def anyOverrides(self,) -> Any:
        """
        anyOverrides() -> bool
        If any of the exposed link knobs are overridden it returns with True.
        """
        ...
    def modified(self,) -> Any:
        """
        modified() -> bool
        Returns True if the anything within the livegroup has changed.
        """
        ...
    def reload(self,) -> Any:
        """
        reload() -> None
        Reloads the livegroup from the livegroups source file. 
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
    begin: Any = None
    canSetInput: Any = None
    channels: Any = None
    clearCallbacks: Any = None
    clearCustomIcon: Any = None
    cloneInstanceIndex: Any = None
    cloneInstanceNode: Any = None
    cloneInstances: Any = None
    clones: Any = None
    connectInput: Any = None
    connectSelectedNodes: Any = None
    deepSample: Any = None
    deepSampleCount: Any = None
    dependencies: Any = None
    dependent: Any = None
    end: Any = None
    error: Any = None
    executePythonCallback: Any = None
    expand: Any = None
    fileDependencies: Any = None
    findNode: Any = None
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
    node: Any = None
    nodes: Any = None
    numKnobs: Any = None
    numNodes: Any = None
    opHashes: Any = None
    optionalInput: Any = None
    output: Any = None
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
    run: Any = None
    running: Any = None
    sample: Any = None
    screenHeight: Any = None
    screenWidth: Any = None
    selectOnly: Any = None
    selectedNode: Any = None
    selectedNodes: Any = None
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
    splaySelectedNodes: Any = None
    subgraphLocked: Any = None
    treeHasError: Any = None
    unlink: Any = None
    unlock: Any = None
    upstreamFrameRange: Any = None
    width: Any = None
    writeKnobs: Any = None
    xpos: Any = None
    ypos: Any = None
