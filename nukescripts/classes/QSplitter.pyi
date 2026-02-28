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

class QSplitter(QFrame):
    """
    QSplitter(self, arg__1: PySide6.QtCore.Qt.Orientation, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
    QSplitter(self, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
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
        __init__(self, arg__1: PySide6.QtCore.Qt.Orientation, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
        __init__(self, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None

        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def addWidget(self, widget: PySide6.QtWidgets.QWidget) -> Any:
        """
        addWidget(self, widget: PySide6.QtWidgets.QWidget) -> None
        """
        ...
    def changeEvent(self, arg__1: PySide6.QtCore.QEvent) -> Any:
        """
        changeEvent(self, arg__1: PySide6.QtCore.QEvent) -> None
        """
        ...
    def childEvent(self, arg__1: PySide6.QtCore.QChildEvent) -> Any:
        """
        childEvent(self, arg__1: PySide6.QtCore.QChildEvent) -> None
        """
        ...
    def childrenCollapsible(self) -> Any:
        """
        childrenCollapsible(self) -> bool
        """
        ...
    def closestLegalPosition(self, arg__1: int, arg__2: int) -> Any:
        """
        closestLegalPosition(self, arg__1: int, arg__2: int) -> int
        """
        ...
    def count(self) -> Any:
        """
        count(self) -> int
        """
        ...
    def createHandle(self) -> Any:
        """
        createHandle(self) -> PySide6.QtWidgets.QSplitterHandle
        """
        ...
    def event(self, arg__1: PySide6.QtCore.QEvent) -> Any:
        """
        event(self, arg__1: PySide6.QtCore.QEvent) -> bool
        """
        ...
    def getRange(self, index: int) -> Any:
        """
        getRange(self, index: int) -> object
        """
        ...
    def handle(self, index: int) -> Any:
        """
        handle(self, index: int) -> PySide6.QtWidgets.QSplitterHandle
        """
        ...
    def handleWidth(self) -> Any:
        """
        handleWidth(self) -> int
        """
        ...
    def indexOf(self, w: PySide6.QtWidgets.QWidget) -> Any:
        """
        indexOf(self, w: PySide6.QtWidgets.QWidget) -> int
        """
        ...
    def insertWidget(self, index: int, widget: PySide6.QtWidgets.QWidget) -> Any:
        """
        insertWidget(self, index: int, widget: PySide6.QtWidgets.QWidget) -> None
        """
        ...
    def isCollapsible(self, index: int) -> Any:
        """
        isCollapsible(self, index: int) -> bool
        """
        ...
    def minimumSizeHint(self) -> Any:
        """
        minimumSizeHint(self) -> PySide6.QtCore.QSize
        """
        ...
    def moveSplitter(self, pos: int, index: int) -> Any:
        """
        moveSplitter(self, pos: int, index: int) -> None
        """
        ...
    def opaqueResize(self) -> Any:
        """
        opaqueResize(self) -> bool
        """
        ...
    def orientation(self) -> Any:
        """
        orientation(self) -> PySide6.QtCore.Qt.Orientation
        """
        ...
    def refresh(self) -> Any:
        """
        refresh(self) -> None
        """
        ...
    def replaceWidget(self, index: int, widget: PySide6.QtWidgets.QWidget) -> Any:
        """
        replaceWidget(self, index: int, widget: PySide6.QtWidgets.QWidget) -> PySide6.QtWidgets.QWidget
        """
        ...
    def resizeEvent(self, arg__1: PySide6.QtGui.QResizeEvent) -> Any:
        """
        resizeEvent(self, arg__1: PySide6.QtGui.QResizeEvent) -> None
        """
        ...
    def restoreState(self, state: Union[PySide6.QtCore.QByteArray, bytes]) -> Any:
        """
        restoreState(self, state: Union[PySide6.QtCore.QByteArray, bytes]) -> bool
        """
        ...
    def saveState(self) -> Any:
        """
        saveState(self) -> PySide6.QtCore.QByteArray
        """
        ...
    def setChildrenCollapsible(self, arg__1: bool) -> Any:
        """
        setChildrenCollapsible(self, arg__1: bool) -> None
        """
        ...
    def setCollapsible(self, index: int, arg__2: bool) -> Any:
        """
        setCollapsible(self, index: int, arg__2: bool) -> None
        """
        ...
    def setHandleWidth(self, arg__1: int) -> Any:
        """
        setHandleWidth(self, arg__1: int) -> None
        """
        ...
    def setOpaqueResize(self, opaque: bool = True) -> Any:
        """
        setOpaqueResize(self, opaque: bool = True) -> None
        """
        ...
    def setOrientation(self, arg__1: PySide6.QtCore.Qt.Orientation) -> Any:
        """
        setOrientation(self, arg__1: PySide6.QtCore.Qt.Orientation) -> None
        """
        ...
    def setRubberBand(self, position: int) -> Any:
        """
        setRubberBand(self, position: int) -> None
        """
        ...
    def setSizes(self, list: Sequence[int]) -> Any:
        """
        setSizes(self, list: Sequence[int]) -> None
        """
        ...
    def setStretchFactor(self, index: int, stretch: int) -> Any:
        """
        setStretchFactor(self, index: int, stretch: int) -> None
        """
        ...
    def sizeHint(self) -> Any:
        """
        sizeHint(self) -> PySide6.QtCore.QSize
        """
        ...
    def sizes(self) -> Any:
        """
        sizes(self) -> List[int]
        """
        ...
    def widget(self, index: int) -> Any:
        """
        widget(self, index: int) -> PySide6.QtWidgets.QWidget
        """
        ...
    splitterMoved = Signal()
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
    contextMenuEvent: Any = None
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
    focusInEvent: Any = None
    focusNextChild: Any = None
    focusNextPrevChild: Any = None
    focusOutEvent: Any = None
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
    heightForWidth: Any = None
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
    keyPressEvent: Any = None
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
    mouseMoveEvent: Any = None
    mousePressEvent: Any = None
    mouseReleaseEvent: Any = None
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
    paintEvent: Any = None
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
