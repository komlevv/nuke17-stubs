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

class TableDelegate(QStyledItemDelegate):
    """
    QStyledItemDelegate(self, parent: Optional[PySide6.QtCore.QObject] = None) -> None
    """
    def initStyleOption(self, option, index) -> Any:
        """
        initStyleOption(self, option: PySide6.QtWidgets.QStyleOptionViewItem, index: Union[PySide6.QtCore.QModelIndex, PySide6.QtCore.QPersistentModelIndex]) -> None
        """
        ...
    staticMetaObject: Any = None
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    EndEditHint: Any = None
    blockSignals: Any = None
    childEvent: Any = None
    children: Any = None
    closeEditor: Any = None
    commitData: Any = None
    connect: Any = None
    connectNotify: Any = None
    createEditor: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    destroyEditor: Any = None
    destroyed: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    displayText: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    editorEvent: Any = None
    emit: Any = None
    event: Any = None
    eventFilter: Any = None
    findChild: Any = None
    findChildren: Any = None
    helpEvent: Any = None
    inherits: Any = None
    installEventFilter: Any = None
    isQuickItemType: Any = None
    isSignalConnected: Any = None
    isWidgetType: Any = None
    isWindowType: Any = None
    itemEditorFactory: Any = None
    killTimer: Any = None
    metaObject: Any = None
    moveToThread: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    paint: Any = None
    paintingRoles: Any = None
    parent: Any = None
    property: Any = None
    receivers: Any = None
    removeEventFilter: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setEditorData: Any = None
    setItemEditorFactory: Any = None
    setModelData: Any = None
    setObjectName: Any = None
    setParent: Any = None
    setProperty: Any = None
    signalsBlocked: Any = None
    sizeHint: Any = None
    sizeHintChanged: Any = None
    startTimer: Any = None
    thread: Any = None
    timerEvent: Any = None
    tr: Any = None
    updateEditorGeometry: Any = None
