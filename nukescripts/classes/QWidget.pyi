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

class QWidget(QObject):
    """
    QWidget(self, parent: Optional[PySide6.QtWidgets.QWidget] = None, f: PySide6.QtCore.Qt.WindowType = Default(Qt.WindowFlags)) -> None
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __repr__(self, ) -> Any:
        """
        Return repr(self).
        """
        ...
    def __setattr__(self, name, value, ) -> Any:
        """
        Implement setattr(self, name, value).
        """
        ...
    def __delattr__(self, name, ) -> Any:
        """
        Implement delattr(self, name).
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        __init__(self, parent: Optional[PySide6.QtWidgets.QWidget] = None, f: PySide6.QtCore.Qt.WindowType = Default(Qt.WindowFlags)) -> None

        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def acceptDrops(self) -> Any:
        """
        acceptDrops(self) -> bool
        """
        ...
    def accessibleDescription(self) -> Any:
        """
        accessibleDescription(self) -> str
        """
        ...
    def accessibleName(self) -> Any:
        """
        accessibleName(self) -> str
        """
        ...
    def actionEvent(self, event: PySide6.QtGui.QActionEvent) -> Any:
        """
        actionEvent(self, event: PySide6.QtGui.QActionEvent) -> None
        """
        ...
    def actions(self) -> Any:
        """
        actions(self) -> List[PySide6.QtGui.QAction]
        """
        ...
    def activateWindow(self) -> Any:
        """
        activateWindow(self) -> None
        """
        ...
    def addAction(self, action: PySide6.QtGui.QAction) -> Any:
        """
        addAction(self, action: PySide6.QtGui.QAction) -> None
        addAction(self, icon: Union[PySide6.QtGui.QIcon, PySide6.QtGui.QPixmap], text: str) -> PySide6.QtGui.QAction
        addAction(self, icon: Union[PySide6.QtGui.QIcon, PySide6.QtGui.QPixmap], text: str, callable: object) -> PySide6.QtGui.QAction
        addAction(self, icon: Union[PySide6.QtGui.QIcon, PySide6.QtGui.QPixmap], text: str, receiver: PySide6.QtCore.QObject, member: bytes, type: PySide6.QtCore.Qt.ConnectionType = Instance(Qt.AutoConnection)) -> PySide6.QtGui.QAction
        addAction(self, icon: Union[PySide6.QtGui.QIcon, PySide6.QtGui.QPixmap], text: str, shortcut: Union[PySide6.QtGui.QKeySequence, PySide6.QtCore.QKeyCombination, PySide6.QtGui.QKeySequence.StandardKey, str, int]) -> PySide6.QtGui.QAction
        addAction(self, icon: Union[PySide6.QtGui.QIcon, PySide6.QtGui.QPixmap], text: str, shortcut: Union[PySide6.QtGui.QKeySequence, PySide6.QtCore.QKeyCombination, PySide6.QtGui.QKeySequence.StandardKey, str, int], callable: object) -> PySide6.QtGui.QAction
        addAction(self, icon: Union[PySide6.QtGui.QIcon, PySide6.QtGui.QPixmap], text: str, shortcut: Union[PySide6.QtGui.QKeySequence, PySide6.QtCore.QKeyCombination, PySide6.QtGui.QKeySequence.StandardKey, str, int], receiver: PySide6.QtCore.QObject, member: bytes, type: PySide6.QtCore.Qt.ConnectionType = Instance(Qt.AutoConnection)) -> PySide6.QtGui.QAction
        addAction(self, text: str) -> PySide6.QtGui.QAction
        addAction(self, text: str, callable: object) -> PySide6.QtGui.QAction
        addAction(self, text: str, receiver: PySide6.QtCore.QObject, member: bytes, type: PySide6.QtCore.Qt.ConnectionType = Instance(Qt.AutoConnection)) -> PySide6.QtGui.QAction
        addAction(self, text: str, shortcut: Union[PySide6.QtGui.QKeySequence, PySide6.QtCore.QKeyCombination, PySide6.QtGui.QKeySequence.StandardKey, str, int]) -> PySide6.QtGui.QAction
        addAction(self, text: str, shortcut: Union[PySide6.QtGui.QKeySequence, PySide6.QtCore.QKeyCombination, PySide6.QtGui.QKeySequence.StandardKey, str, int], callable: object) -> PySide6.QtGui.QAction
        addAction(self, text: str, shortcut: Union[PySide6.QtGui.QKeySequence, PySide6.QtCore.QKeyCombination, PySide6.QtGui.QKeySequence.StandardKey, str, int], receiver: PySide6.QtCore.QObject, member: bytes, type: PySide6.QtCore.Qt.ConnectionType = Instance(Qt.AutoConnection)) -> PySide6.QtGui.QAction
        """
        ...
    def addActions(self, actions: Sequence[PySide6.QtGui.QAction]) -> Any:
        """
        addActions(self, actions: Sequence[PySide6.QtGui.QAction]) -> None
        """
        ...
    def adjustSize(self) -> Any:
        """
        adjustSize(self) -> None
        """
        ...
    def autoFillBackground(self) -> Any:
        """
        autoFillBackground(self) -> bool
        """
        ...
    def backgroundRole(self) -> Any:
        """
        backgroundRole(self) -> PySide6.QtGui.QPalette.ColorRole
        """
        ...
    def backingStore(self) -> Any:
        """
        backingStore(self) -> PySide6.QtGui.QBackingStore
        """
        ...
    def baseSize(self) -> Any:
        """
        baseSize(self) -> PySide6.QtCore.QSize
        """
        ...
    def changeEvent(self, event: PySide6.QtCore.QEvent) -> Any:
        """
        changeEvent(self, event: PySide6.QtCore.QEvent) -> None
        """
        ...
    def childAt(self, p: PySide6.QtCore.QPoint) -> Any:
        """
        childAt(self, p: PySide6.QtCore.QPoint) -> PySide6.QtWidgets.QWidget
        childAt(self, x: int, y: int) -> PySide6.QtWidgets.QWidget
        """
        ...
    def childrenRect(self) -> Any:
        """
        childrenRect(self) -> PySide6.QtCore.QRect
        """
        ...
    def childrenRegion(self) -> Any:
        """
        childrenRegion(self) -> PySide6.QtGui.QRegion
        """
        ...
    def clearFocus(self) -> Any:
        """
        clearFocus(self) -> None
        """
        ...
    def clearMask(self) -> Any:
        """
        clearMask(self) -> None
        """
        ...
    def close(self) -> Any:
        """
        close(self) -> bool
        """
        ...
    def closeEvent(self, event: PySide6.QtGui.QCloseEvent) -> Any:
        """
        closeEvent(self, event: PySide6.QtGui.QCloseEvent) -> None
        """
        ...
    def contentsMargins(self) -> Any:
        """
        contentsMargins(self) -> PySide6.QtCore.QMargins
        """
        ...
    def contentsRect(self) -> Any:
        """
        contentsRect(self) -> PySide6.QtCore.QRect
        """
        ...
    def contextMenuEvent(self, event: PySide6.QtGui.QContextMenuEvent) -> Any:
        """
        contextMenuEvent(self, event: PySide6.QtGui.QContextMenuEvent) -> None
        """
        ...
    def contextMenuPolicy(self) -> Any:
        """
        contextMenuPolicy(self) -> PySide6.QtCore.Qt.ContextMenuPolicy
        """
        ...
    def create(self, arg__1: int = 0, initializeWindow: bool = True, destroyOldWindow: bool = True) -> Any:
        """
        create(self, arg__1: int = 0, initializeWindow: bool = True, destroyOldWindow: bool = True) -> None
        """
        ...
    def createWinId(self) -> Any:
        """
        createWinId(self) -> None
        """
        ...
    def staticmethod(self,function) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, argN):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def cursor(self) -> Any:
        """
        cursor(self) -> PySide6.QtGui.QCursor
        """
        ...
    def destroy(self, destroyWindow: bool = True, destroySubWindows: bool = True) -> Any:
        """
        destroy(self, destroyWindow: bool = True, destroySubWindows: bool = True) -> None
        """
        ...
    def devType(self) -> Any:
        """
        devType(self) -> int
        """
        ...
    def dragEnterEvent(self, event: PySide6.QtGui.QDragEnterEvent) -> Any:
        """
        dragEnterEvent(self, event: PySide6.QtGui.QDragEnterEvent) -> None
        """
        ...
    def dragLeaveEvent(self, event: PySide6.QtGui.QDragLeaveEvent) -> Any:
        """
        dragLeaveEvent(self, event: PySide6.QtGui.QDragLeaveEvent) -> None
        """
        ...
    def dragMoveEvent(self, event: PySide6.QtGui.QDragMoveEvent) -> Any:
        """
        dragMoveEvent(self, event: PySide6.QtGui.QDragMoveEvent) -> None
        """
        ...
    def dropEvent(self, event: PySide6.QtGui.QDropEvent) -> Any:
        """
        dropEvent(self, event: PySide6.QtGui.QDropEvent) -> None
        """
        ...
    def effectiveWinId(self) -> Any:
        """
        effectiveWinId(self) -> int
        """
        ...
    def ensurePolished(self) -> Any:
        """
        ensurePolished(self) -> None
        """
        ...
    def enterEvent(self, event: PySide6.QtGui.QEnterEvent) -> Any:
        """
        enterEvent(self, event: PySide6.QtGui.QEnterEvent) -> None
        """
        ...
    def event(self, event: PySide6.QtCore.QEvent) -> Any:
        """
        event(self, event: PySide6.QtCore.QEvent) -> bool
        """
        ...
    def staticmethod(self,function) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, argN):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def focusInEvent(self, event: PySide6.QtGui.QFocusEvent) -> Any:
        """
        focusInEvent(self, event: PySide6.QtGui.QFocusEvent) -> None
        """
        ...
    def focusNextChild(self) -> Any:
        """
        focusNextChild(self) -> bool
        """
        ...
    def focusNextPrevChild(self, next: bool) -> Any:
        """
        focusNextPrevChild(self, next: bool) -> bool
        """
        ...
    def focusOutEvent(self, event: PySide6.QtGui.QFocusEvent) -> Any:
        """
        focusOutEvent(self, event: PySide6.QtGui.QFocusEvent) -> None
        """
        ...
    def focusPolicy(self) -> Any:
        """
        focusPolicy(self) -> PySide6.QtCore.Qt.FocusPolicy
        """
        ...
    def focusPreviousChild(self) -> Any:
        """
        focusPreviousChild(self) -> bool
        """
        ...
    def focusProxy(self) -> Any:
        """
        focusProxy(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def focusWidget(self) -> Any:
        """
        focusWidget(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def font(self) -> Any:
        """
        font(self) -> PySide6.QtGui.QFont
        """
        ...
    def fontInfo(self) -> Any:
        """
        fontInfo(self) -> PySide6.QtGui.QFontInfo
        """
        ...
    def fontMetrics(self) -> Any:
        """
        fontMetrics(self) -> PySide6.QtGui.QFontMetrics
        """
        ...
    def foregroundRole(self) -> Any:
        """
        foregroundRole(self) -> PySide6.QtGui.QPalette.ColorRole
        """
        ...
    def frameGeometry(self) -> Any:
        """
        frameGeometry(self) -> PySide6.QtCore.QRect
        """
        ...
    def frameSize(self) -> Any:
        """
        frameSize(self) -> PySide6.QtCore.QSize
        """
        ...
    def geometry(self) -> Any:
        """
        geometry(self) -> PySide6.QtCore.QRect
        """
        ...
    def QRect(self,0, 0, -1, -1)) -> Any:
        """
        grab(self, rectangle: PySide6.QtCore.QRect = PySide6.QtCore.QRect(0, 0, -1, -1)) -> PySide6.QtGui.QPixmap
        """
        ...
    def grabGesture(self, type: PySide6.QtCore.Qt.GestureType, flags: PySide6.QtCore.Qt.GestureFlag = Default(self,Qt.GestureFlags)) -> Any:
        """
        grabGesture(self, type: PySide6.QtCore.Qt.GestureType, flags: PySide6.QtCore.Qt.GestureFlag = Default(Qt.GestureFlags)) -> None
        """
        ...
    def grabKeyboard(self) -> Any:
        """
        grabKeyboard(self) -> None
        """
        ...
    def grabMouse(self) -> Any:
        """
        grabMouse(self) -> None
        grabMouse(self, arg__1: Union[PySide6.QtGui.QCursor, PySide6.QtCore.Qt.CursorShape, PySide6.QtGui.QPixmap]) -> None
        """
        ...
    def grabShortcut(self, key: Union[PySide6.QtGui.QKeySequence, PySide6.QtCore.QKeyCombination, PySide6.QtGui.QKeySequence.StandardKey, str, int], context: PySide6.QtCore.Qt.ShortcutContext = Instance(self,Qt.WindowShortcut)) -> Any:
        """
        grabShortcut(self, key: Union[PySide6.QtGui.QKeySequence, PySide6.QtCore.QKeyCombination, PySide6.QtGui.QKeySequence.StandardKey, str, int], context: PySide6.QtCore.Qt.ShortcutContext = Instance(Qt.WindowShortcut)) -> int
        """
        ...
    def graphicsEffect(self) -> Any:
        """
        graphicsEffect(self) -> PySide6.QtWidgets.QGraphicsEffect
        """
        ...
    def graphicsProxyWidget(self) -> Any:
        """
        graphicsProxyWidget(self) -> PySide6.QtWidgets.QGraphicsProxyWidget
        """
        ...
    def hasFocus(self) -> Any:
        """
        hasFocus(self) -> bool
        """
        ...
    def hasHeightForWidth(self) -> Any:
        """
        hasHeightForWidth(self) -> bool
        """
        ...
    def hasMouseTracking(self) -> Any:
        """
        hasMouseTracking(self) -> bool
        """
        ...
    def hasTabletTracking(self) -> Any:
        """
        hasTabletTracking(self) -> bool
        """
        ...
    def height(self) -> Any:
        """
        height(self) -> int
        """
        ...
    def heightForWidth(self, arg__1: int) -> Any:
        """
        heightForWidth(self, arg__1: int) -> int
        """
        ...
    def hide(self) -> Any:
        """
        hide(self) -> None
        """
        ...
    def hideEvent(self, event: PySide6.QtGui.QHideEvent) -> Any:
        """
        hideEvent(self, event: PySide6.QtGui.QHideEvent) -> None
        """
        ...
    def initPainter(self, painter: PySide6.QtGui.QPainter) -> Any:
        """
        initPainter(self, painter: PySide6.QtGui.QPainter) -> None
        """
        ...
    def inputMethodEvent(self, event: PySide6.QtGui.QInputMethodEvent) -> Any:
        """
        inputMethodEvent(self, event: PySide6.QtGui.QInputMethodEvent) -> None
        """
        ...
    def inputMethodHints(self) -> Any:
        """
        inputMethodHints(self) -> PySide6.QtCore.Qt.InputMethodHint
        """
        ...
    def inputMethodQuery(self, arg__1: PySide6.QtCore.Qt.InputMethodQuery) -> Any:
        """
        inputMethodQuery(self, arg__1: PySide6.QtCore.Qt.InputMethodQuery) -> Any
        """
        ...
    def insertAction(self, before: PySide6.QtGui.QAction, action: PySide6.QtGui.QAction) -> Any:
        """
        insertAction(self, before: PySide6.QtGui.QAction, action: PySide6.QtGui.QAction) -> None
        """
        ...
    def insertActions(self, before: PySide6.QtGui.QAction, actions: Sequence[PySide6.QtGui.QAction]) -> Any:
        """
        insertActions(self, before: PySide6.QtGui.QAction, actions: Sequence[PySide6.QtGui.QAction]) -> None
        """
        ...
    def internalWinId(self) -> Any:
        """
        internalWinId(self) -> int
        """
        ...
    def isActiveWindow(self) -> Any:
        """
        isActiveWindow(self) -> bool
        """
        ...
    def isAncestorOf(self, child: PySide6.QtWidgets.QWidget) -> Any:
        """
        isAncestorOf(self, child: PySide6.QtWidgets.QWidget) -> bool
        """
        ...
    def isEnabled(self) -> Any:
        """
        isEnabled(self) -> bool
        """
        ...
    def isEnabledTo(self, arg__1: PySide6.QtWidgets.QWidget) -> Any:
        """
        isEnabledTo(self, arg__1: PySide6.QtWidgets.QWidget) -> bool
        """
        ...
    def isFullScreen(self) -> Any:
        """
        isFullScreen(self) -> bool
        """
        ...
    def isHidden(self) -> Any:
        """
        isHidden(self) -> bool
        """
        ...
    def isLeftToRight(self) -> Any:
        """
        isLeftToRight(self) -> bool
        """
        ...
    def isMaximized(self) -> Any:
        """
        isMaximized(self) -> bool
        """
        ...
    def isMinimized(self) -> Any:
        """
        isMinimized(self) -> bool
        """
        ...
    def isModal(self) -> Any:
        """
        isModal(self) -> bool
        """
        ...
    def isRightToLeft(self) -> Any:
        """
        isRightToLeft(self) -> bool
        """
        ...
    def isTopLevel(self) -> Any:
        """
        isTopLevel(self) -> bool
        """
        ...
    def isVisible(self) -> Any:
        """
        isVisible(self) -> bool
        """
        ...
    def isVisibleTo(self, arg__1: PySide6.QtWidgets.QWidget) -> Any:
        """
        isVisibleTo(self, arg__1: PySide6.QtWidgets.QWidget) -> bool
        """
        ...
    def isWindow(self) -> Any:
        """
        isWindow(self) -> bool
        """
        ...
    def isWindowModified(self) -> Any:
        """
        isWindowModified(self) -> bool
        """
        ...
    def keyPressEvent(self, event: PySide6.QtGui.QKeyEvent) -> Any:
        """
        keyPressEvent(self, event: PySide6.QtGui.QKeyEvent) -> None
        """
        ...
    def keyReleaseEvent(self, event: PySide6.QtGui.QKeyEvent) -> Any:
        """
        keyReleaseEvent(self, event: PySide6.QtGui.QKeyEvent) -> None
        """
        ...
    def staticmethod(self,function) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, argN):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def layout(self) -> Any:
        """
        layout(self) -> PySide6.QtWidgets.QLayout
        """
        ...
    def layoutDirection(self) -> Any:
        """
        layoutDirection(self) -> PySide6.QtCore.Qt.LayoutDirection
        """
        ...
    def leaveEvent(self, event: PySide6.QtCore.QEvent) -> Any:
        """
        leaveEvent(self, event: PySide6.QtCore.QEvent) -> None
        """
        ...
    def locale(self) -> Any:
        """
        locale(self) -> PySide6.QtCore.QLocale
        """
        ...
    def lower(self) -> Any:
        """
        lower(self) -> None
        """
        ...
    def mapFrom(self, arg__1: PySide6.QtWidgets.QWidget, arg__2: PySide6.QtCore.QPoint) -> Any:
        """
        mapFrom(self, arg__1: PySide6.QtWidgets.QWidget, arg__2: PySide6.QtCore.QPoint) -> PySide6.QtCore.QPoint
        mapFrom(self, arg__1: PySide6.QtWidgets.QWidget, arg__2: Union[PySide6.QtCore.QPointF, PySide6.QtCore.QPoint, PySide6.QtGui.QPainterPath.Element]) -> PySide6.QtCore.QPointF
        """
        ...
    def mapFromGlobal(self, arg__1: PySide6.QtCore.QPoint) -> Any:
        """
        mapFromGlobal(self, arg__1: PySide6.QtCore.QPoint) -> PySide6.QtCore.QPoint
        mapFromGlobal(self, arg__1: Union[PySide6.QtCore.QPointF, PySide6.QtCore.QPoint, PySide6.QtGui.QPainterPath.Element]) -> PySide6.QtCore.QPointF
        """
        ...
    def mapFromParent(self, arg__1: PySide6.QtCore.QPoint) -> Any:
        """
        mapFromParent(self, arg__1: PySide6.QtCore.QPoint) -> PySide6.QtCore.QPoint
        mapFromParent(self, arg__1: Union[PySide6.QtCore.QPointF, PySide6.QtCore.QPoint, PySide6.QtGui.QPainterPath.Element]) -> PySide6.QtCore.QPointF
        """
        ...
    def mapTo(self, arg__1: PySide6.QtWidgets.QWidget, arg__2: PySide6.QtCore.QPoint) -> Any:
        """
        mapTo(self, arg__1: PySide6.QtWidgets.QWidget, arg__2: PySide6.QtCore.QPoint) -> PySide6.QtCore.QPoint
        mapTo(self, arg__1: PySide6.QtWidgets.QWidget, arg__2: Union[PySide6.QtCore.QPointF, PySide6.QtCore.QPoint, PySide6.QtGui.QPainterPath.Element]) -> PySide6.QtCore.QPointF
        """
        ...
    def mapToGlobal(self, arg__1: PySide6.QtCore.QPoint) -> Any:
        """
        mapToGlobal(self, arg__1: PySide6.QtCore.QPoint) -> PySide6.QtCore.QPoint
        mapToGlobal(self, arg__1: Union[PySide6.QtCore.QPointF, PySide6.QtCore.QPoint, PySide6.QtGui.QPainterPath.Element]) -> PySide6.QtCore.QPointF
        """
        ...
    def mapToParent(self, arg__1: PySide6.QtCore.QPoint) -> Any:
        """
        mapToParent(self, arg__1: PySide6.QtCore.QPoint) -> PySide6.QtCore.QPoint
        mapToParent(self, arg__1: Union[PySide6.QtCore.QPointF, PySide6.QtCore.QPoint, PySide6.QtGui.QPainterPath.Element]) -> PySide6.QtCore.QPointF
        """
        ...
    def mask(self) -> Any:
        """
        mask(self) -> PySide6.QtGui.QRegion
        """
        ...
    def maximumHeight(self) -> Any:
        """
        maximumHeight(self) -> int
        """
        ...
    def maximumSize(self) -> Any:
        """
        maximumSize(self) -> PySide6.QtCore.QSize
        """
        ...
    def maximumWidth(self) -> Any:
        """
        maximumWidth(self) -> int
        """
        ...
    def metric(self, arg__1: PySide6.QtGui.QPaintDevice.PaintDeviceMetric) -> Any:
        """
        metric(self, arg__1: PySide6.QtGui.QPaintDevice.PaintDeviceMetric) -> int
        """
        ...
    def minimumHeight(self) -> Any:
        """
        minimumHeight(self) -> int
        """
        ...
    def minimumSize(self) -> Any:
        """
        minimumSize(self) -> PySide6.QtCore.QSize
        """
        ...
    def minimumSizeHint(self) -> Any:
        """
        minimumSizeHint(self) -> PySide6.QtCore.QSize
        """
        ...
    def minimumWidth(self) -> Any:
        """
        minimumWidth(self) -> int
        """
        ...
    def mouseDoubleClickEvent(self, event: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mouseDoubleClickEvent(self, event: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def staticmethod(self,function) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, argN):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def mouseMoveEvent(self, event: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mouseMoveEvent(self, event: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def mousePressEvent(self, event: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mousePressEvent(self, event: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def mouseReleaseEvent(self, event: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mouseReleaseEvent(self, event: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def move(self, arg__1: PySide6.QtCore.QPoint) -> Any:
        """
        move(self, arg__1: PySide6.QtCore.QPoint) -> None
        move(self, x: int, y: int) -> None
        """
        ...
    def moveEvent(self, event: PySide6.QtGui.QMoveEvent) -> Any:
        """
        moveEvent(self, event: PySide6.QtGui.QMoveEvent) -> None
        """
        ...
    def nativeEvent(self, eventType: Union[PySide6.QtCore.QByteArray, bytes], message: int) -> Any:
        """
        nativeEvent(self, eventType: Union[PySide6.QtCore.QByteArray, bytes], message: int) -> object
        """
        ...
    def nativeParentWidget(self) -> Any:
        """
        nativeParentWidget(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def nextInFocusChain(self) -> Any:
        """
        nextInFocusChain(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def normalGeometry(self) -> Any:
        """
        normalGeometry(self) -> PySide6.QtCore.QRect
        """
        ...
    def overrideWindowFlags(self, type: PySide6.QtCore.Qt.WindowType) -> Any:
        """
        overrideWindowFlags(self, type: PySide6.QtCore.Qt.WindowType) -> None
        """
        ...
    def overrideWindowState(self, state: PySide6.QtCore.Qt.WindowState) -> Any:
        """
        overrideWindowState(self, state: PySide6.QtCore.Qt.WindowState) -> None
        """
        ...
    def paintEngine(self) -> Any:
        """
        paintEngine(self) -> PySide6.QtGui.QPaintEngine
        """
        ...
    def paintEvent(self, event: PySide6.QtGui.QPaintEvent) -> Any:
        """
        paintEvent(self, event: PySide6.QtGui.QPaintEvent) -> None
        """
        ...
    def palette(self) -> Any:
        """
        palette(self) -> PySide6.QtGui.QPalette
        """
        ...
    def parentWidget(self) -> Any:
        """
        parentWidget(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def pos(self) -> Any:
        """
        pos(self) -> PySide6.QtCore.QPoint
        """
        ...
    def previousInFocusChain(self) -> Any:
        """
        previousInFocusChain(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def raise_(self) -> Any:
        """
        raise_(self) -> None
        """
        ...
    def rect(self) -> Any:
        """
        rect(self) -> PySide6.QtCore.QRect
        """
        ...
    def redirected(self, offset: PySide6.QtCore.QPoint) -> Any:
        """
        redirected(self, offset: PySide6.QtCore.QPoint) -> PySide6.QtGui.QPaintDevice
        """
        ...
    def releaseKeyboard(self) -> Any:
        """
        releaseKeyboard(self) -> None
        """
        ...
    def releaseMouse(self) -> Any:
        """
        releaseMouse(self) -> None
        """
        ...
    def releaseShortcut(self, id: int) -> Any:
        """
        releaseShortcut(self, id: int) -> None
        """
        ...
    def removeAction(self, action: PySide6.QtGui.QAction) -> Any:
        """
        removeAction(self, action: PySide6.QtGui.QAction) -> None
        """
        ...
    def RenderFlags(self,QWidget.RenderFlag.DrawWindowBackground | QWidget.RenderFlag.DrawChildren))) -> Any:
        """
        render(self, painter: PySide6.QtGui.QPainter, targetOffset: PySide6.QtCore.QPoint, sourceRegion: Union[PySide6.QtGui.QRegion, PySide6.QtGui.QBitmap, PySide6.QtGui.QPolygon, PySide6.QtCore.QRect] = Default(QRegion), renderFlags: PySide6.QtWidgets.QWidget.RenderFlag = Instance(QWidget.RenderFlags(QWidget.RenderFlag.DrawWindowBackground | QWidget.RenderFlag.DrawChildren))) -> None
        render(self, target: PySide6.QtGui.QPaintDevice, targetOffset: PySide6.QtCore.QPoint = Default(QPoint), sourceRegion: Union[PySide6.QtGui.QRegion, PySide6.QtGui.QBitmap, PySide6.QtGui.QPolygon, PySide6.QtCore.QRect] = Default(QRegion), renderFlags: PySide6.QtWidgets.QWidget.RenderFlag = Instance(QWidget.RenderFlags(QWidget.RenderFlag.DrawWindowBackground | QWidget.RenderFlag.DrawChildren))) -> None
        """
        ...
    def repaint(self) -> Any:
        """
        repaint(self) -> None
        repaint(self, arg__1: PySide6.QtCore.QRect) -> None
        repaint(self, arg__1: Union[PySide6.QtGui.QRegion, PySide6.QtGui.QBitmap, PySide6.QtGui.QPolygon, PySide6.QtCore.QRect]) -> None
        repaint(self, x: int, y: int, w: int, h: int) -> None
        """
        ...
    def resize(self, arg__1: PySide6.QtCore.QSize) -> Any:
        """
        resize(self, arg__1: PySide6.QtCore.QSize) -> None
        resize(self, w: int, h: int) -> None
        """
        ...
    def resizeEvent(self, event: PySide6.QtGui.QResizeEvent) -> Any:
        """
        resizeEvent(self, event: PySide6.QtGui.QResizeEvent) -> None
        """
        ...
    def restoreGeometry(self, geometry: Union[PySide6.QtCore.QByteArray, bytes]) -> Any:
        """
        restoreGeometry(self, geometry: Union[PySide6.QtCore.QByteArray, bytes]) -> bool
        """
        ...
    def saveGeometry(self) -> Any:
        """
        saveGeometry(self) -> PySide6.QtCore.QByteArray
        """
        ...
    def screen(self) -> Any:
        """
        screen(self) -> PySide6.QtGui.QScreen
        """
        ...
    def scroll(self, dx: int, dy: int) -> Any:
        """
        scroll(self, dx: int, dy: int) -> None
        scroll(self, dx: int, dy: int, arg__3: PySide6.QtCore.QRect) -> None
        """
        ...
    def setAcceptDrops(self, on: bool) -> Any:
        """
        setAcceptDrops(self, on: bool) -> None
        """
        ...
    def setAccessibleDescription(self, description: str) -> Any:
        """
        setAccessibleDescription(self, description: str) -> None
        """
        ...
    def setAccessibleName(self, name: str) -> Any:
        """
        setAccessibleName(self, name: str) -> None
        """
        ...
    def setAttribute(self, arg__1: PySide6.QtCore.Qt.WidgetAttribute, on: bool = True) -> Any:
        """
        setAttribute(self, arg__1: PySide6.QtCore.Qt.WidgetAttribute, on: bool = True) -> None
        """
        ...
    def setAutoFillBackground(self, enabled: bool) -> Any:
        """
        setAutoFillBackground(self, enabled: bool) -> None
        """
        ...
    def setBackgroundRole(self, arg__1: PySide6.QtGui.QPalette.ColorRole) -> Any:
        """
        setBackgroundRole(self, arg__1: PySide6.QtGui.QPalette.ColorRole) -> None
        """
        ...
    def setBaseSize(self, arg__1: PySide6.QtCore.QSize) -> Any:
        """
        setBaseSize(self, arg__1: PySide6.QtCore.QSize) -> None
        setBaseSize(self, basew: int, baseh: int) -> None
        """
        ...
    def setContentsMargins(self, left: int, top: int, right: int, bottom: int) -> Any:
        """
        setContentsMargins(self, left: int, top: int, right: int, bottom: int) -> None
        setContentsMargins(self, margins: PySide6.QtCore.QMargins) -> None
        """
        ...
    def setContextMenuPolicy(self, policy: PySide6.QtCore.Qt.ContextMenuPolicy) -> Any:
        """
        setContextMenuPolicy(self, policy: PySide6.QtCore.Qt.ContextMenuPolicy) -> None
        """
        ...
    def setCursor(self, arg__1: Union[PySide6.QtGui.QCursor, PySide6.QtCore.Qt.CursorShape, PySide6.QtGui.QPixmap]) -> Any:
        """
        setCursor(self, arg__1: Union[PySide6.QtGui.QCursor, PySide6.QtCore.Qt.CursorShape, PySide6.QtGui.QPixmap]) -> None
        """
        ...
    def setDisabled(self, arg__1: bool) -> Any:
        """
        setDisabled(self, arg__1: bool) -> None
        """
        ...
    def setEnabled(self, arg__1: bool) -> Any:
        """
        setEnabled(self, arg__1: bool) -> None
        """
        ...
    def setFixedHeight(self, h: int) -> Any:
        """
        setFixedHeight(self, h: int) -> None
        """
        ...
    def setFixedSize(self, arg__1: PySide6.QtCore.QSize) -> Any:
        """
        setFixedSize(self, arg__1: PySide6.QtCore.QSize) -> None
        setFixedSize(self, w: int, h: int) -> None
        """
        ...
    def setFixedWidth(self, w: int) -> Any:
        """
        setFixedWidth(self, w: int) -> None
        """
        ...
    def setFocus(self) -> Any:
        """
        setFocus(self) -> None
        setFocus(self, reason: PySide6.QtCore.Qt.FocusReason) -> None
        """
        ...
    def setFocusPolicy(self, policy: PySide6.QtCore.Qt.FocusPolicy) -> Any:
        """
        setFocusPolicy(self, policy: PySide6.QtCore.Qt.FocusPolicy) -> None
        """
        ...
    def setFocusProxy(self, arg__1: PySide6.QtWidgets.QWidget) -> Any:
        """
        setFocusProxy(self, arg__1: PySide6.QtWidgets.QWidget) -> None
        """
        ...
    def setFont(self, arg__1: Union[PySide6.QtGui.QFont, str, Sequence[str]]) -> Any:
        """
        setFont(self, arg__1: Union[PySide6.QtGui.QFont, str, Sequence[str]]) -> None
        """
        ...
    def setForegroundRole(self, arg__1: PySide6.QtGui.QPalette.ColorRole) -> Any:
        """
        setForegroundRole(self, arg__1: PySide6.QtGui.QPalette.ColorRole) -> None
        """
        ...
    def setGeometry(self, arg__1: PySide6.QtCore.QRect) -> Any:
        """
        setGeometry(self, arg__1: PySide6.QtCore.QRect) -> None
        setGeometry(self, x: int, y: int, w: int, h: int) -> None
        """
        ...
    def setGraphicsEffect(self, effect: PySide6.QtWidgets.QGraphicsEffect) -> Any:
        """
        setGraphicsEffect(self, effect: PySide6.QtWidgets.QGraphicsEffect) -> None
        """
        ...
    def setHidden(self, hidden: bool) -> Any:
        """
        setHidden(self, hidden: bool) -> None
        """
        ...
    def setInputMethodHints(self, hints: PySide6.QtCore.Qt.InputMethodHint) -> Any:
        """
        setInputMethodHints(self, hints: PySide6.QtCore.Qt.InputMethodHint) -> None
        """
        ...
    def setLayout(self, arg__1: PySide6.QtWidgets.QLayout) -> Any:
        """
        setLayout(self, arg__1: PySide6.QtWidgets.QLayout) -> None
        """
        ...
    def setLayoutDirection(self, direction: PySide6.QtCore.Qt.LayoutDirection) -> Any:
        """
        setLayoutDirection(self, direction: PySide6.QtCore.Qt.LayoutDirection) -> None
        """
        ...
    def setLocale(self, locale: Union[PySide6.QtCore.QLocale, PySide6.QtCore.QLocale.Language]) -> Any:
        """
        setLocale(self, locale: Union[PySide6.QtCore.QLocale, PySide6.QtCore.QLocale.Language]) -> None
        """
        ...
    def setMask(self, arg__1: Union[PySide6.QtGui.QBitmap, str]) -> Any:
        """
        setMask(self, arg__1: Union[PySide6.QtGui.QBitmap, str]) -> None
        setMask(self, arg__1: Union[PySide6.QtGui.QRegion, PySide6.QtGui.QBitmap, PySide6.QtGui.QPolygon, PySide6.QtCore.QRect]) -> None
        """
        ...
    def setMaximumHeight(self, maxh: int) -> Any:
        """
        setMaximumHeight(self, maxh: int) -> None
        """
        ...
    def setMaximumSize(self, arg__1: PySide6.QtCore.QSize) -> Any:
        """
        setMaximumSize(self, arg__1: PySide6.QtCore.QSize) -> None
        setMaximumSize(self, maxw: int, maxh: int) -> None
        """
        ...
    def setMaximumWidth(self, maxw: int) -> Any:
        """
        setMaximumWidth(self, maxw: int) -> None
        """
        ...
    def setMinimumHeight(self, minh: int) -> Any:
        """
        setMinimumHeight(self, minh: int) -> None
        """
        ...
    def setMinimumSize(self, arg__1: PySide6.QtCore.QSize) -> Any:
        """
        setMinimumSize(self, arg__1: PySide6.QtCore.QSize) -> None
        setMinimumSize(self, minw: int, minh: int) -> None
        """
        ...
    def setMinimumWidth(self, minw: int) -> Any:
        """
        setMinimumWidth(self, minw: int) -> None
        """
        ...
    def setMouseTracking(self, enable: bool) -> Any:
        """
        setMouseTracking(self, enable: bool) -> None
        """
        ...
    def setPalette(self, arg__1: Union[PySide6.QtGui.QPalette, PySide6.QtCore.Qt.GlobalColor, PySide6.QtGui.QColor]) -> Any:
        """
        setPalette(self, arg__1: Union[PySide6.QtGui.QPalette, PySide6.QtCore.Qt.GlobalColor, PySide6.QtGui.QColor]) -> None
        """
        ...
    def setParent(self, parent: Optional[PySide6.QtWidgets.QWidget]) -> Any:
        """
        setParent(self, parent: Optional[PySide6.QtWidgets.QWidget]) -> None
        setParent(self, parent: Optional[PySide6.QtWidgets.QWidget], f: PySide6.QtCore.Qt.WindowType) -> None
        """
        ...
    def setScreen(self, arg__1: PySide6.QtGui.QScreen) -> Any:
        """
        setScreen(self, arg__1: PySide6.QtGui.QScreen) -> None
        """
        ...
    def setShortcutAutoRepeat(self, id: int, enable: bool = True) -> Any:
        """
        setShortcutAutoRepeat(self, id: int, enable: bool = True) -> None
        """
        ...
    def setShortcutEnabled(self, id: int, enable: bool = True) -> Any:
        """
        setShortcutEnabled(self, id: int, enable: bool = True) -> None
        """
        ...
    def setSizeIncrement(self, arg__1: PySide6.QtCore.QSize) -> Any:
        """
        setSizeIncrement(self, arg__1: PySide6.QtCore.QSize) -> None
        setSizeIncrement(self, w: int, h: int) -> None
        """
        ...
    def setSizePolicy(self, arg__1: PySide6.QtWidgets.QSizePolicy) -> Any:
        """
        setSizePolicy(self, arg__1: PySide6.QtWidgets.QSizePolicy) -> None
        setSizePolicy(self, horizontal: PySide6.QtWidgets.QSizePolicy.Policy, vertical: PySide6.QtWidgets.QSizePolicy.Policy) -> None
        """
        ...
    def setStatusTip(self, arg__1: str) -> Any:
        """
        setStatusTip(self, arg__1: str) -> None
        """
        ...
    def setStyle(self, arg__1: PySide6.QtWidgets.QStyle) -> Any:
        """
        setStyle(self, arg__1: PySide6.QtWidgets.QStyle) -> None
        """
        ...
    def setStyleSheet(self, styleSheet: str) -> Any:
        """
        setStyleSheet(self, styleSheet: str) -> None
        """
        ...
    def staticmethod(self,function) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, argN):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def setTabletTracking(self, enable: bool) -> Any:
        """
        setTabletTracking(self, enable: bool) -> None
        """
        ...
    def setToolTip(self, arg__1: str) -> Any:
        """
        setToolTip(self, arg__1: str) -> None
        """
        ...
    def setToolTipDuration(self, msec: int) -> Any:
        """
        setToolTipDuration(self, msec: int) -> None
        """
        ...
    def setUpdatesEnabled(self, enable: bool) -> Any:
        """
        setUpdatesEnabled(self, enable: bool) -> None
        """
        ...
    def setVisible(self, visible: bool) -> Any:
        """
        setVisible(self, visible: bool) -> None
        """
        ...
    def setWhatsThis(self, arg__1: str) -> Any:
        """
        setWhatsThis(self, arg__1: str) -> None
        """
        ...
    def setWindowFilePath(self, filePath: str) -> Any:
        """
        setWindowFilePath(self, filePath: str) -> None
        """
        ...
    def setWindowFlag(self, arg__1: PySide6.QtCore.Qt.WindowType, on: bool = True) -> Any:
        """
        setWindowFlag(self, arg__1: PySide6.QtCore.Qt.WindowType, on: bool = True) -> None
        """
        ...
    def setWindowFlags(self, type: PySide6.QtCore.Qt.WindowType) -> Any:
        """
        setWindowFlags(self, type: PySide6.QtCore.Qt.WindowType) -> None
        """
        ...
    def setWindowIcon(self, icon: Union[PySide6.QtGui.QIcon, PySide6.QtGui.QPixmap]) -> Any:
        """
        setWindowIcon(self, icon: Union[PySide6.QtGui.QIcon, PySide6.QtGui.QPixmap]) -> None
        """
        ...
    def setWindowIconText(self, arg__1: str) -> Any:
        """
        setWindowIconText(self, arg__1: str) -> None
        """
        ...
    def setWindowModality(self, windowModality: PySide6.QtCore.Qt.WindowModality) -> Any:
        """
        setWindowModality(self, windowModality: PySide6.QtCore.Qt.WindowModality) -> None
        """
        ...
    def setWindowModified(self, arg__1: bool) -> Any:
        """
        setWindowModified(self, arg__1: bool) -> None
        """
        ...
    def setWindowOpacity(self, level: float) -> Any:
        """
        setWindowOpacity(self, level: float) -> None
        """
        ...
    def setWindowRole(self, arg__1: str) -> Any:
        """
        setWindowRole(self, arg__1: str) -> None
        """
        ...
    def setWindowState(self, state: PySide6.QtCore.Qt.WindowState) -> Any:
        """
        setWindowState(self, state: PySide6.QtCore.Qt.WindowState) -> None
        """
        ...
    def setWindowTitle(self, arg__1: str) -> Any:
        """
        setWindowTitle(self, arg__1: str) -> None
        """
        ...
    def sharedPainter(self) -> Any:
        """
        sharedPainter(self) -> PySide6.QtGui.QPainter
        """
        ...
    def show(self) -> Any:
        """
        show(self) -> None
        """
        ...
    def showEvent(self, event: PySide6.QtGui.QShowEvent) -> Any:
        """
        showEvent(self, event: PySide6.QtGui.QShowEvent) -> None
        """
        ...
    def showFullScreen(self) -> Any:
        """
        showFullScreen(self) -> None
        """
        ...
    def showMaximized(self) -> Any:
        """
        showMaximized(self) -> None
        """
        ...
    def showMinimized(self) -> Any:
        """
        showMinimized(self) -> None
        """
        ...
    def showNormal(self) -> Any:
        """
        showNormal(self) -> None
        """
        ...
    def size(self) -> Any:
        """
        size(self) -> PySide6.QtCore.QSize
        """
        ...
    def sizeHint(self) -> Any:
        """
        sizeHint(self) -> PySide6.QtCore.QSize
        """
        ...
    def sizeIncrement(self) -> Any:
        """
        sizeIncrement(self) -> PySide6.QtCore.QSize
        """
        ...
    def sizePolicy(self) -> Any:
        """
        sizePolicy(self) -> PySide6.QtWidgets.QSizePolicy
        """
        ...
    def stackUnder(self, arg__1: PySide6.QtWidgets.QWidget) -> Any:
        """
        stackUnder(self, arg__1: PySide6.QtWidgets.QWidget) -> None
        """
        ...
    def statusTip(self) -> Any:
        """
        statusTip(self) -> str
        """
        ...
    def style(self) -> Any:
        """
        style(self) -> PySide6.QtWidgets.QStyle
        """
        ...
    def styleSheet(self) -> Any:
        """
        styleSheet(self) -> str
        """
        ...
    def tabletEvent(self, event: PySide6.QtGui.QTabletEvent) -> Any:
        """
        tabletEvent(self, event: PySide6.QtGui.QTabletEvent) -> None
        """
        ...
    def testAttribute(self, arg__1: PySide6.QtCore.Qt.WidgetAttribute) -> Any:
        """
        testAttribute(self, arg__1: PySide6.QtCore.Qt.WidgetAttribute) -> bool
        """
        ...
    def toolTip(self) -> Any:
        """
        toolTip(self) -> str
        """
        ...
    def toolTipDuration(self) -> Any:
        """
        toolTipDuration(self) -> int
        """
        ...
    def topLevelWidget(self) -> Any:
        """
        topLevelWidget(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def underMouse(self) -> Any:
        """
        underMouse(self) -> bool
        """
        ...
    def ungrabGesture(self, type: PySide6.QtCore.Qt.GestureType) -> Any:
        """
        ungrabGesture(self, type: PySide6.QtCore.Qt.GestureType) -> None
        """
        ...
    def unsetCursor(self) -> Any:
        """
        unsetCursor(self) -> None
        """
        ...
    def unsetLayoutDirection(self) -> Any:
        """
        unsetLayoutDirection(self) -> None
        """
        ...
    def unsetLocale(self) -> Any:
        """
        unsetLocale(self) -> None
        """
        ...
    def update(self) -> Any:
        """
        update(self) -> None
        update(self, arg__1: PySide6.QtCore.QRect) -> None
        update(self, arg__1: Union[PySide6.QtGui.QRegion, PySide6.QtGui.QBitmap, PySide6.QtGui.QPolygon, PySide6.QtCore.QRect]) -> None
        update(self, x: int, y: int, w: int, h: int) -> None
        """
        ...
    def updateGeometry(self) -> Any:
        """
        updateGeometry(self) -> None
        """
        ...
    def updateMicroFocus(self, query: PySide6.QtCore.Qt.InputMethodQuery = Instance(self,Qt.ImQueryAll)) -> Any:
        """
        updateMicroFocus(self, query: PySide6.QtCore.Qt.InputMethodQuery = Instance(Qt.ImQueryAll)) -> None
        """
        ...
    def updatesEnabled(self) -> Any:
        """
        updatesEnabled(self) -> bool
        """
        ...
    def visibleRegion(self) -> Any:
        """
        visibleRegion(self) -> PySide6.QtGui.QRegion
        """
        ...
    def whatsThis(self) -> Any:
        """
        whatsThis(self) -> str
        """
        ...
    def wheelEvent(self, event: PySide6.QtGui.QWheelEvent) -> Any:
        """
        wheelEvent(self, event: PySide6.QtGui.QWheelEvent) -> None
        """
        ...
    def width(self) -> Any:
        """
        width(self) -> int
        """
        ...
    def winId(self) -> Any:
        """
        winId(self) -> int
        """
        ...
    def window(self) -> Any:
        """
        window(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def windowFilePath(self) -> Any:
        """
        windowFilePath(self) -> str
        """
        ...
    def windowFlags(self) -> Any:
        """
        windowFlags(self) -> PySide6.QtCore.Qt.WindowType
        """
        ...
    def windowHandle(self) -> Any:
        """
        windowHandle(self) -> PySide6.QtGui.QWindow
        """
        ...
    def windowIcon(self) -> Any:
        """
        windowIcon(self) -> PySide6.QtGui.QIcon
        """
        ...
    def windowIconText(self) -> Any:
        """
        windowIconText(self) -> str
        """
        ...
    def windowModality(self) -> Any:
        """
        windowModality(self) -> PySide6.QtCore.Qt.WindowModality
        """
        ...
    def windowOpacity(self) -> Any:
        """
        windowOpacity(self) -> float
        """
        ...
    def windowRole(self) -> Any:
        """
        windowRole(self) -> str
        """
        ...
    def windowState(self) -> Any:
        """
        windowState(self) -> PySide6.QtCore.Qt.WindowState
        """
        ...
    def windowTitle(self) -> Any:
        """
        windowTitle(self) -> str
        """
        ...
    def windowType(self) -> Any:
        """
        windowType(self) -> PySide6.QtCore.Qt.WindowType
        """
        ...
    def x(self) -> Any:
        """
        x(self) -> int
        """
        ...
    def y(self) -> Any:
        """
        y(self) -> int
        """
        ...
    RenderFlag: Any = None
    windowIconTextChanged = Signal()
    windowIconChanged = Signal()
    customContextMenuRequested = Signal()
    windowTitleChanged = Signal()
    staticMetaObject: Any = None
    PaintDeviceMetric: Any = None
    blockSignals: Any = None
    childEvent: Any = None
    children: Any = None
    colorCount: Any = None
    connect: Any = None
    connectNotify: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    depth: Any = None
    destroyed: Any = None
    devicePixelRatio: Any = None
    devicePixelRatioF: Any = None
    devicePixelRatioFScale: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    emit: Any = None
    eventFilter: Any = None
    findChild: Any = None
    findChildren: Any = None
    heightMM: Any = None
    inherits: Any = None
    installEventFilter: Any = None
    isQuickItemType: Any = None
    isSignalConnected: Any = None
    isWidgetType: Any = None
    isWindowType: Any = None
    killTimer: Any = None
    logicalDpiX: Any = None
    logicalDpiY: Any = None
    metaObject: Any = None
    moveToThread: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    painters: Any = None
    paintingActive: Any = None
    parent: Any = None
    physicalDpiX: Any = None
    physicalDpiY: Any = None
    property: Any = None
    receivers: Any = None
    removeEventFilter: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setObjectName: Any = None
    setProperty: Any = None
    signalsBlocked: Any = None
    startTimer: Any = None
    thread: Any = None
    timerEvent: Any = None
    tr: Any = None
    widthMM: Any = None
