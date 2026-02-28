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

class Gsv_Knob(Knob):
    """
    A knob which holds the Graph Variables created within the scope of this group.

    GSV knobs show variables inherited from parent groups.  If these are modified
    then the inherited variables are overridden once they reach the scope of this
    group. In addition, the root group node shows the variables introduced by all
    groups in the script.  This allows the root node to update GSVs within all
    VariableGroups.  Note that VariableGroup scoped variables are still held by
    their respective groups; renaming or removing the VariableGroups will rename
    or remove all the GSV within the VariableGroup scope.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __hash__(self, ) -> Any:
        """
        Return hash(self).
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def value(self,) -> Any:
        """
        value() -> dict

        Return the GSV sets.

        @return:
          GSV sets as a dictionary of dictionaries.
          Keys are the set names (including `__default__`).
          Values are dictionaries of the variables.
          Variables are returned as ``{variable_name: variable_value}``.
        @rtype: dict

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          sets = knob.value()
        """
        ...
    def getValue(self,) -> Any:
        """
        getValue() -> dict

        Return the GSV sets.

        @return:
          GSV sets as a dictionary of dictionaries.
          Keys are the set names (including `__default__`).
          Values are dictionaries of the variables.
          Variables are returned as ``{variable_name: variable_value}``.
        @rtype: dict

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          sets = knob.getValue()
        """
        ...
    def setValue(self,value) -> Any:
        """
        self.setValue(value) -> None

        Set the GSV sets as a dictionary of dictionaries.

        @param value:
          GSV sets as a dictionary of dictionaries.
          Keys are the set names (including `__default__`).
          Values are dictionaries of the variables.
          Variable are set as ``{variable_name: variable_value}``.
        @type value: dict
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          knob.setValue(
            {
              '__default__': {'dk1': 'dv1', 'dk2': 'dv2'},
              'Custom': {'ck1': 'cv1', 'ck2': 'cv2'}
            }
          )
        """
        ...
    def getGsvValue(self,path) -> Any:
        """
        getGsvValue(path) -> str

        Return the value of the Graph Scope Variable.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @return: Return the value of the Graph Scope Variable.
        @rtype: str

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          value = knob.getGsvValue(path)
        """
        ...
    def setGsvValue(self, path, value, dataType:list, listOptions:list) -> bool:
        """
        setGsvValue(path, value, dataType, listOptions) -> bool

        Set the value of the Graph Scope Variable.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @param value: The value of the Graph Scope Variable.
        @type value: str
        @param dataType: The type of data to store in the GSV (string/integer/list).
        @type dataType: nuke.gsv.DataType, optional
        @param listOptions: The available options for a list variable.
        @type listOptions: list, optional
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the GSV was set successfully.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          value = 'Clip1234'
          knob.setGsvValue(path, value)
        """
        ...
    def addGsv(self, path, value, dataType:list, listOptions:list) -> bool:
        """
        addGsv(path, value, dataType, listOptions) -> bool

        Add the Graph Scope Variable.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @param value: The value of the Graph Scope Variable.
        @type value: str
        @param dataType: The type of data to store in the GSV (string/integer/list).
        @type dataType: nuke.gsv.DataType, optional
        @param listOptions: The available options for a list variable.
        @type listOptions: list, optional
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the GSV was added successfully.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          value = 'Clip1234'
          knob.addGsv(path, value)
        """
        ...
    def addGsvSet(self,path) -> bool:
        """
        addGsvSet(path) -> bool

        Add a GSV set to the containing group.

        @param path:
          The path to the GSV set.
          The path format is ``[GroupName.][GroupName...]SetName``.
        @type path: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the GSV set was successfully added.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01'
          knob.addGsvSet(path)
        """
        ...
    def removeGsv(self,path) -> bool:
        """
        removeGsv(path) -> bool

        Remove a GSV from the containing variable set.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the GSV was successfully removed.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.removeGsv(path)
        """
        ...
    def removeGsvSet(self,path) -> bool:
        """
        removeGsvSet(path) -> bool

        Remove a GSV set from the containing group.

        @param path:
          The path to the GSV set.
          The path format is ``[GroupName.][GroupName...]SetName``.
        @type path: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the GSV set was successfully added.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01'
          knob.removeGsvSet(path)
        """
        ...
    def renameGsv(self, path, name:str) -> bool:
        """
        renameGsv(path, name) -> bool

        Rename a GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @param name: The new variable name.
        @type name: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the GSV was successfully renamed.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.OldVariableName'
          knob.renameGsv(path, 'NewVariableName')
        """
        ...
    def renameGsvSet(self, path, name:str) -> bool:
        """
        renameGsvSet(path, name) -> bool

        Rename a GSV set.

        @param path:
          The path to the GSV set.
          The path format is ``[GroupName.][GroupName...]SetName``.
        @type path: str
        @param name: The new variable set name.
        @type name: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the GSV set was successfully renamed.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.OldVariableSet'
          knob.renameGsvSet(path, 'NewVariableSet')
        """
        ...
    def contains(self,path) -> str:
        """
        contains(path) -> bool

        Return True if the path exist relative to the GSV knob.

        This function does not make distinction between the element types for
        the given path i.e. the path must include the GSV set name when checking
        for a variable in the `__default__` variable set.

        @param path:
          The path to test.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: Return True if the path exist relative to the GSV knob.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.contains(path)
        """
        ...
    def containsGsv(self,path) -> str:
        """
        containsGsv(path) -> bool

        Return True if the path exist relative to the GSV knob.

        This function does not make distinction between the element types for
        the given path i.e. the path must include the GSV set name when checking
        for a variable in the `__default__` variable set.

        @param path:
          The path to test.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: Return True if the path exist relative to the GSV knob.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.containsGsv(path)
        """
        ...
    def containsGsvSet(self,path) -> str:
        """
        containsGsvSet(path) -> bool

        Return True if the path to the GSV set exists relative to the GSV knob.

        @param path:
          The path to test.
          The path format is ``[GroupName.][GroupName...]SetName``.
        @type path: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: Return True if the path exist relative to the GSV knob.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01'
          knob.containsGsvSet(path)
        """
        ...
    def isFavorite(self,path) -> str:
        """
        isFavorite(path) -> bool

        Return True if the GSV under this path is marked as a favorite.

        Favorite variables are shown in Nuke's Variables Panel.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @return: Return True if the GSV under this path is marked as a favorite.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.isFavorite(path)
        """
        ...
    def setFavorite(self,path, value) -> bool:
        """
        setFavorite(path, value) -> bool

        Set the favorite property of a GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @param value:
          True to add to favorites.
          False to remove from favorites.
        @type value: bool
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the favorite property was successfully updated.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.setFavorite(path, True)
        """
        ...
    def getDataType(self,path) -> list:
        """
        getDataType(path) -> nuke.gsv.DataType

        Return the data type of the GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @return: The type of data stored in the GSV (string/integer/list).
        @rtype: nuke.gsv.DataType

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          dataType = knob.getDataType(path)
        """
        ...
    def setDataType(self, path, value:list) -> bool:
        """
        setDataType(path, value) -> bool

        Set the data type of the GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @param value: The type of data stored in the GSV (string/integer/list).
        @type value: nuke.gsv.DataType
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the data type was set successfully.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.setDataType(path, nuke.gsv.DataType.List)
        """
        ...
    def getListOptions(self,path) -> list:
        """
        getListOptions(path) -> list

        Return the value options for a list GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @raise ValueError: If the path does not point to a list GSV.
        @return: Return the value options for a list GSV.
        @rtype: list

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          listOptions = knob.getListOptions(path)
        """
        ...
    def setListOptions(self, path, list:list) -> bool:
        """
        setListOptions(path, list) -> bool

        Set the value options for a list GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @param list: List of value options
        @type list: list
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the value options were set successfully.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.setListOptions(path, ['shot01', 'shot02'])
        """
        ...
    def label(self,) -> str:
        """
        label() -> str

        Return the label for the GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @return: Return the label for the GSV.
        @rtype: str

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          label = knob.label(path)
        """
        ...
    def getLabel(self,) -> str:
        """
        getLabel() -> str

        Return the label for the GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @return: Return the label for the GSV.
        @rtype: str

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          label = knob.getLabel(path)
        """
        ...
    def setLabel(self, path, value:str) -> str:
        """
        setLabel(path, value) -> bool

        Set the label for the GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @param value: The label text.
        @type value: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the label was set successfully.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.setLabel(path, 'Custom Label')
        """
        ...
    def tooltip(self,) -> str:
        """
        tooltip() -> str

        Return the tooltip for the GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @return: Return the tooltip for the GSV.
        @rtype: str

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          tooltip = knob.tooltip(path)
        """
        ...
    def getTooltip(self,) -> str:
        """
        getTooltip() -> str

        Return the tooltip for the GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @return: Return the tooltip for the GSV.
        @rtype: str

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          tooltip = knob.getTooltip(path)
        """
        ...
    def setTooltip(self, path, value:str) -> str:
        """
        setTooltip(path, value) -> bool

        Set the tooltip for the GSV.

        @param path:
          The path to the GSV.
          The path format is ``[GroupName.][GroupName...]SetName.VariableName``.
        @type path: str
        @param value: The tooltip text.
        @type value: str
        @raise RuntimeError: If the knob is locked.
        @raise ValueError: If the knob is read only.
        @return: True if the label was set successfully.
        @rtype: bool

        *Example*::

          root = nuke.root()
          knob = root['gsv']
          path = 'VariableGroup1.VariableSet_01.Variable_01'
          knob.setTooltip(path, 'Custom Tooltip')
        """
        ...
    Class: Any = None
    ClassID: Any = None
    clearAnimated: Any = None
    clearFlag: Any = None
    critical: Any = None
    debug: Any = None
    enabled: Any = None
    error: Any = None
    fromScript: Any = None
    fullyQualifiedName: Any = None
    getAuthorMode: Any = None
    getAuthorModes: Any = None
    getDerivative: Any = None
    getFlag: Any = None
    getIntegral: Any = None
    getKeyIndex: Any = None
    getKeyList: Any = None
    getKeyTime: Any = None
    getNthDerivative: Any = None
    getNumKeys: Any = None
    getValueAt: Any = None
    hasExpression: Any = None
    isAnimated: Any = None
    isKey: Any = None
    isKeyAt: Any = None
    makeWidget: Any = None
    name: Any = None
    node: Any = None
    notDefault: Any = None
    removeKey: Any = None
    removeKeyAt: Any = None
    resetToDefault: Any = None
    setAnimated: Any = None
    setAuthorMode: Any = None
    setEnabled: Any = None
    setExpression: Any = None
    setFlag: Any = None
    setName: Any = None
    setValueAt: Any = None
    setVisible: Any = None
    toScript: Any = None
    toScriptPrefix: Any = None
    visible: Any = None
    warning: Any = None
