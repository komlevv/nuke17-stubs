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

class InputHighlighter(QSyntaxHighlighter):
    """
    QSyntaxHighlighter(self, parent: PySide6.QtCore.QObject) -> None
    QSyntaxHighlighter(self, parent: PySide6.QtGui.QTextDocument) -> None
    """
    def __init__(self, doc, parent=None) -> Any:
        """
        __init__(self, parent: PySide6.QtCore.QObject) -> None
        __init__(self, parent: PySide6.QtGui.QTextDocument) -> None

        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def highlightBlock(self, text) -> Any:
        """
        highlightBlock(self, text: str) -> None
        """
        ...
    staticMetaObject: Any = None
    blockSignals: Any = None
    childEvent: Any = None
    children: Any = None
    connect: Any = None
    connectNotify: Any = None
    currentBlock: Any = None
    currentBlockState: Any = None
    currentBlockUserData: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    destroyed: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    document: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    emit: Any = None
    event: Any = None
    eventFilter: Any = None
    findChild: Any = None
    findChildren: Any = None
    format: Any = None
    inherits: Any = None
    installEventFilter: Any = None
    isQuickItemType: Any = None
    isSignalConnected: Any = None
    isWidgetType: Any = None
    isWindowType: Any = None
    killTimer: Any = None
    metaObject: Any = None
    moveToThread: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    parent: Any = None
    previousBlockState: Any = None
    property: Any = None
    receivers: Any = None
    rehighlight: Any = None
    rehighlightBlock: Any = None
    removeEventFilter: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setCurrentBlockState: Any = None
    setCurrentBlockUserData: Any = None
    setDocument: Any = None
    setFormat: Any = None
    setObjectName: Any = None
    setParent: Any = None
    setProperty: Any = None
    signalsBlocked: Any = None
    startTimer: Any = None
    thread: Any = None
    timerEvent: Any = None
    tr: Any = None
