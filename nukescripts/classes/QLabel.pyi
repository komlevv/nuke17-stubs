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

class QLabel(QFrame):
    """
    QLabel(self, parent: Optional[PySide6.QtWidgets.QWidget] = None, f: PySide6.QtCore.Qt.WindowType = Default(Qt.WindowFlags)) -> None
    QLabel(self, text: str, parent: Optional[PySide6.QtWidgets.QWidget] = None, f: PySide6.QtCore.Qt.WindowType = Default(Qt.WindowFlags)) -> None
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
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
        __init__(self, text: str, parent: Optional[PySide6.QtWidgets.QWidget] = None, f: PySide6.QtCore.Qt.WindowType = Default(Qt.WindowFlags)) -> None

        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def alignment(self) -> Any:
        """
        alignment(self) -> PySide6.QtCore.Qt.AlignmentFlag
        """
        ...
    def buddy(self) -> Any:
        """
        buddy(self) -> PySide6.QtWidgets.QWidget
        """
        ...
    def changeEvent(self, arg__1: PySide6.QtCore.QEvent) -> Any:
        """
        changeEvent(self, arg__1: PySide6.QtCore.QEvent) -> None
        """
        ...
    def clear(self) -> Any:
        """
        clear(self) -> None
        """
        ...
    def contextMenuEvent(self, ev: PySide6.QtGui.QContextMenuEvent) -> Any:
        """
        contextMenuEvent(self, ev: PySide6.QtGui.QContextMenuEvent) -> None
        """
        ...
    def event(self, e: PySide6.QtCore.QEvent) -> Any:
        """
        event(self, e: PySide6.QtCore.QEvent) -> bool
        """
        ...
    def focusInEvent(self, ev: PySide6.QtGui.QFocusEvent) -> Any:
        """
        focusInEvent(self, ev: PySide6.QtGui.QFocusEvent) -> None
        """
        ...
    def focusNextPrevChild(self, next: bool) -> Any:
        """
        focusNextPrevChild(self, next: bool) -> bool
        """
        ...
    def focusOutEvent(self, ev: PySide6.QtGui.QFocusEvent) -> Any:
        """
        focusOutEvent(self, ev: PySide6.QtGui.QFocusEvent) -> None
        """
        ...
    def hasScaledContents(self) -> Any:
        """
        hasScaledContents(self) -> bool
        """
        ...
    def hasSelectedText(self) -> Any:
        """
        hasSelectedText(self) -> bool
        """
        ...
    def heightForWidth(self, arg__1: int) -> Any:
        """
        heightForWidth(self, arg__1: int) -> int
        """
        ...
    def indent(self) -> Any:
        """
        indent(self) -> int
        """
        ...
    def keyPressEvent(self, ev: PySide6.QtGui.QKeyEvent) -> Any:
        """
        keyPressEvent(self, ev: PySide6.QtGui.QKeyEvent) -> None
        """
        ...
    def margin(self) -> Any:
        """
        margin(self) -> int
        """
        ...
    def minimumSizeHint(self) -> Any:
        """
        minimumSizeHint(self) -> PySide6.QtCore.QSize
        """
        ...
    def mouseMoveEvent(self, ev: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mouseMoveEvent(self, ev: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def mousePressEvent(self, ev: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mousePressEvent(self, ev: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def mouseReleaseEvent(self, ev: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mouseReleaseEvent(self, ev: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def movie(self) -> Any:
        """
        movie(self) -> PySide6.QtGui.QMovie
        """
        ...
    def openExternalLinks(self) -> Any:
        """
        openExternalLinks(self) -> bool
        """
        ...
    def paintEvent(self, arg__1: PySide6.QtGui.QPaintEvent) -> Any:
        """
        paintEvent(self, arg__1: PySide6.QtGui.QPaintEvent) -> None
        """
        ...
    def picture(self) -> Any:
        """
        picture(self) -> PySide6.QtGui.QPicture
        """
        ...
    def pixmap(self) -> Any:
        """
        pixmap(self) -> PySide6.QtGui.QPixmap
        """
        ...
    def selectedText(self) -> Any:
        """
        selectedText(self) -> str
        """
        ...
    def selectionStart(self) -> Any:
        """
        selectionStart(self) -> int
        """
        ...
    def setAlignment(self, arg__1: PySide6.QtCore.Qt.AlignmentFlag) -> Any:
        """
        setAlignment(self, arg__1: PySide6.QtCore.Qt.AlignmentFlag) -> None
        """
        ...
    def setBuddy(self, arg__1: PySide6.QtWidgets.QWidget) -> Any:
        """
        setBuddy(self, arg__1: PySide6.QtWidgets.QWidget) -> None
        """
        ...
    def setIndent(self, arg__1: int) -> Any:
        """
        setIndent(self, arg__1: int) -> None
        """
        ...
    def setMargin(self, arg__1: int) -> Any:
        """
        setMargin(self, arg__1: int) -> None
        """
        ...
    def setMovie(self, movie: PySide6.QtGui.QMovie) -> Any:
        """
        setMovie(self, movie: PySide6.QtGui.QMovie) -> None
        """
        ...
    def setNum(self, arg__1: float) -> Any:
        """
        setNum(self, arg__1: float) -> None
        setNum(self, arg__1: int) -> None
        """
        ...
    def setOpenExternalLinks(self, open: bool) -> Any:
        """
        setOpenExternalLinks(self, open: bool) -> None
        """
        ...
    def setPicture(self, arg__1: Union[PySide6.QtGui.QPicture, int]) -> Any:
        """
        setPicture(self, arg__1: Union[PySide6.QtGui.QPicture, int]) -> None
        """
        ...
    def setPixmap(self, arg__1: Union[PySide6.QtGui.QPixmap, PySide6.QtGui.QImage, str]) -> Any:
        """
        setPixmap(self, arg__1: Union[PySide6.QtGui.QPixmap, PySide6.QtGui.QImage, str]) -> None
        """
        ...
    def setScaledContents(self, arg__1: bool) -> Any:
        """
        setScaledContents(self, arg__1: bool) -> None
        """
        ...
    def setSelection(self, arg__1: int, arg__2: int) -> Any:
        """
        setSelection(self, arg__1: int, arg__2: int) -> None
        """
        ...
    def setText(self, arg__1: str) -> Any:
        """
        setText(self, arg__1: str) -> None
        """
        ...
    def setTextFormat(self, arg__1: PySide6.QtCore.Qt.TextFormat) -> Any:
        """
        setTextFormat(self, arg__1: PySide6.QtCore.Qt.TextFormat) -> None
        """
        ...
    def setTextInteractionFlags(self, flags: PySide6.QtCore.Qt.TextInteractionFlag) -> Any:
        """
        setTextInteractionFlags(self, flags: PySide6.QtCore.Qt.TextInteractionFlag) -> None
        """
        ...
    def setWordWrap(self, on: bool) -> Any:
        """
        setWordWrap(self, on: bool) -> None
        """
        ...
    def sizeHint(self) -> Any:
        """
        sizeHint(self) -> PySide6.QtCore.QSize
        """
        ...
    def text(self) -> Any:
        """
        text(self) -> str
        """
        ...
    def textFormat(self) -> Any:
        """
        textFormat(self) -> PySide6.QtCore.Qt.TextFormat
        """
        ...
    def textInteractionFlags(self) -> Any:
        """
        textInteractionFlags(self) -> PySide6.QtCore.Qt.TextInteractionFlag
        """
        ...
    def wordWrap(self) -> Any:
        """
        wordWrap(self) -> bool
        """
        ...
    linkActivated = Signal()
    linkHovered = Signal()
    staticMetaObject: Any = None
    PaintDeviceMetric: Any = None
    RenderFlag: Any = None
    Shadow: Any = None
    Shape: Any = None
    StyleMask: Any = None
    acceptDrops: Any = None
    accessibleDescription: Any = None
    accessibleName: Any = None
    actionEvent: Any = None
    actions: Any = None
    activateWindow: Any = None
    addAction: Any = None
    addActions: Any = None
    adjustSize: Any = None
    autoFillBackground: Any = None
    backgroundRole: Any = None
    backingStore: Any = None
    baseSize: Any = None
    blockSignals: Any = None
    childAt: Any = None
    childEvent: Any = None
    children: Any = None
    childrenRect: Any = None
    childrenRegion: Any = None
    clearFocus: Any = None
    clearMask: Any = None
    close: Any = None
    closeEvent: Any = None
    colorCount: Any = None
    connect: Any = None
    connectNotify: Any = None
    contentsMargins: Any = None
    contentsRect: Any = None
    contextMenuPolicy: Any = None
    create: Any = None
    createWinId: Any = None
    createWindowContainer: Any = None
    cursor: Any = None
    customContextMenuRequested: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    depth: Any = None
    destroy: Any = None
    destroyed: Any = None
    devType: Any = None
    devicePixelRatio: Any = None
    devicePixelRatioF: Any = None
    devicePixelRatioFScale: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    dragEnterEvent: Any = None
    dragLeaveEvent: Any = None
    dragMoveEvent: Any = None
    drawFrame: Any = None
    dropEvent: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    effectiveWinId: Any = None
    emit: Any = None
    ensurePolished: Any = None
    enterEvent: Any = None
    eventFilter: Any = None
    find: Any = None
    findChild: Any = None
    findChildren: Any = None
    focusNextChild: Any = None
    focusPolicy: Any = None
    focusPreviousChild: Any = None
    focusProxy: Any = None
    focusWidget: Any = None
    font: Any = None
    fontInfo: Any = None
    fontMetrics: Any = None
    foregroundRole: Any = None
    frameGeometry: Any = None
    frameRect: Any = None
    frameShadow: Any = None
    frameShape: Any = None
    frameSize: Any = None
    frameStyle: Any = None
    frameWidth: Any = None
    geometry: Any = None
    grab: Any = None
    grabGesture: Any = None
    grabKeyboard: Any = None
    grabMouse: Any = None
    grabShortcut: Any = None
    graphicsEffect: Any = None
    graphicsProxyWidget: Any = None
    hasFocus: Any = None
    hasHeightForWidth: Any = None
    hasMouseTracking: Any = None
    hasTabletTracking: Any = None
    height: Any = None
    heightMM: Any = None
    hide: Any = None
    hideEvent: Any = None
    inherits: Any = None
    initPainter: Any = None
    initStyleOption: Any = None
    inputMethodEvent: Any = None
    inputMethodHints: Any = None
    inputMethodQuery: Any = None
    insertAction: Any = None
    insertActions: Any = None
    installEventFilter: Any = None
    internalWinId: Any = None
    isActiveWindow: Any = None
    isAncestorOf: Any = None
    isEnabled: Any = None
    isEnabledTo: Any = None
    isFullScreen: Any = None
    isHidden: Any = None
    isLeftToRight: Any = None
    isMaximized: Any = None
    isMinimized: Any = None
    isModal: Any = None
    isQuickItemType: Any = None
    isRightToLeft: Any = None
    isSignalConnected: Any = None
    isTopLevel: Any = None
    isVisible: Any = None
    isVisibleTo: Any = None
    isWidgetType: Any = None
    isWindow: Any = None
    isWindowModified: Any = None
    isWindowType: Any = None
    keyReleaseEvent: Any = None
    keyboardGrabber: Any = None
    killTimer: Any = None
    layout: Any = None
    layoutDirection: Any = None
    leaveEvent: Any = None
    lineWidth: Any = None
    locale: Any = None
    logicalDpiX: Any = None
    logicalDpiY: Any = None
    lower: Any = None
    mapFrom: Any = None
    mapFromGlobal: Any = None
    mapFromParent: Any = None
    mapTo: Any = None
    mapToGlobal: Any = None
    mapToParent: Any = None
    mask: Any = None
    maximumHeight: Any = None
    maximumSize: Any = None
    maximumWidth: Any = None
    metaObject: Any = None
    metric: Any = None
    midLineWidth: Any = None
    minimumHeight: Any = None
    minimumSize: Any = None
    minimumWidth: Any = None
    mouseDoubleClickEvent: Any = None
    mouseGrabber: Any = None
    move: Any = None
    moveEvent: Any = None
    moveToThread: Any = None
    nativeEvent: Any = None
    nativeParentWidget: Any = None
    nextInFocusChain: Any = None
    normalGeometry: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    overrideWindowFlags: Any = None
    overrideWindowState: Any = None
    paintEngine: Any = None
    painters: Any = None
    paintingActive: Any = None
    palette: Any = None
    parent: Any = None
    parentWidget: Any = None
    physicalDpiX: Any = None
    physicalDpiY: Any = None
    pos: Any = None
    previousInFocusChain: Any = None
    property: Any = None
    raise_: Any = None
    receivers: Any = None
    rect: Any = None
    redirected: Any = None
    releaseKeyboard: Any = None
    releaseMouse: Any = None
    releaseShortcut: Any = None
    removeAction: Any = None
    removeEventFilter: Any = None
    render: Any = None
    repaint: Any = None
    resize: Any = None
    resizeEvent: Any = None
    restoreGeometry: Any = None
    saveGeometry: Any = None
    screen: Any = None
    scroll: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setAcceptDrops: Any = None
    setAccessibleDescription: Any = None
    setAccessibleName: Any = None
    setAttribute: Any = None
    setAutoFillBackground: Any = None
    setBackgroundRole: Any = None
    setBaseSize: Any = None
    setContentsMargins: Any = None
    setContextMenuPolicy: Any = None
    setCursor: Any = None
    setDisabled: Any = None
    setEnabled: Any = None
    setFixedHeight: Any = None
    setFixedSize: Any = None
    setFixedWidth: Any = None
    setFocus: Any = None
    setFocusPolicy: Any = None
    setFocusProxy: Any = None
    setFont: Any = None
    setForegroundRole: Any = None
    setFrameRect: Any = None
    setFrameShadow: Any = None
    setFrameShape: Any = None
    setFrameStyle: Any = None
    setGeometry: Any = None
    setGraphicsEffect: Any = None
    setHidden: Any = None
    setInputMethodHints: Any = None
    setLayout: Any = None
    setLayoutDirection: Any = None
    setLineWidth: Any = None
    setLocale: Any = None
    setMask: Any = None
    setMaximumHeight: Any = None
    setMaximumSize: Any = None
    setMaximumWidth: Any = None
    setMidLineWidth: Any = None
    setMinimumHeight: Any = None
    setMinimumSize: Any = None
    setMinimumWidth: Any = None
    setMouseTracking: Any = None
    setObjectName: Any = None
    setPalette: Any = None
    setParent: Any = None
    setProperty: Any = None
    setScreen: Any = None
    setShortcutAutoRepeat: Any = None
    setShortcutEnabled: Any = None
    setSizeIncrement: Any = None
    setSizePolicy: Any = None
    setStatusTip: Any = None
    setStyle: Any = None
    setStyleSheet: Any = None
    setTabOrder: Any = None
    setTabletTracking: Any = None
    setToolTip: Any = None
    setToolTipDuration: Any = None
    setUpdatesEnabled: Any = None
    setVisible: Any = None
    setWhatsThis: Any = None
    setWindowFilePath: Any = None
    setWindowFlag: Any = None
    setWindowFlags: Any = None
    setWindowIcon: Any = None
    setWindowIconText: Any = None
    setWindowModality: Any = None
    setWindowModified: Any = None
    setWindowOpacity: Any = None
    setWindowRole: Any = None
    setWindowState: Any = None
    setWindowTitle: Any = None
    sharedPainter: Any = None
    show: Any = None
    showEvent: Any = None
    showFullScreen: Any = None
    showMaximized: Any = None
    showMinimized: Any = None
    showNormal: Any = None
    signalsBlocked: Any = None
    size: Any = None
    sizeIncrement: Any = None
    sizePolicy: Any = None
    stackUnder: Any = None
    startTimer: Any = None
    statusTip: Any = None
    style: Any = None
    styleSheet: Any = None
    tabletEvent: Any = None
    testAttribute: Any = None
    thread: Any = None
    timerEvent: Any = None
    toolTip: Any = None
    toolTipDuration: Any = None
    topLevelWidget: Any = None
    tr: Any = None
    underMouse: Any = None
    ungrabGesture: Any = None
    unsetCursor: Any = None
    unsetLayoutDirection: Any = None
    unsetLocale: Any = None
    update: Any = None
    updateGeometry: Any = None
    updateMicroFocus: Any = None
    updatesEnabled: Any = None
    visibleRegion: Any = None
    whatsThis: Any = None
    wheelEvent: Any = None
    width: Any = None
    widthMM: Any = None
    winId: Any = None
    window: Any = None
    windowFilePath: Any = None
    windowFlags: Any = None
    windowHandle: Any = None
    windowIcon: Any = None
    windowIconChanged: Any = None
    windowIconText: Any = None
    windowIconTextChanged: Any = None
    windowModality: Any = None
    windowOpacity: Any = None
    windowRole: Any = None
    windowState: Any = None
    windowTitle: Any = None
    windowTitleChanged: Any = None
    windowType: Any = None
    x: Any = None
    y: Any = None
