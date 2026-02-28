"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import typing
from typing import *
import hiero
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class ExportStructureViewer(QWidget):
    """
    QWidget(self, parent: Optional[PySide6.QtWidgets.QWidget] = None, f: PySide6.QtCore.Qt.WindowType = Default(Qt.WindowFlags)) -> None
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
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def addFile(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def addFolder(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def allowNodeDelete(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def clearResolveEntries(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def copy(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def cut(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def exportRootChanged(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def filenameField(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def getWidget(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def handleSelectionChanged(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def initUI(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def itemTypes(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def keyPressEvent(self, event: PySide6.QtGui.QKeyEvent) -> Any:
        """
        keyPressEvent(self, event: PySide6.QtGui.QKeyEvent) -> None
        """
        ...
    def paste(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def refresh(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def refreshContentField(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def removeNode(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def selectFileIfOnlyOne(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def selectFirstFile(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def selection(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def selectionAnchor(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def selectionRect(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def setAllowNodeDelete(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def setExportStructure(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def setItemTypes(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def setProject(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def setResolveEntry(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    EditMode: Any = None
    selectionChanged = Signal()
    structureModified = Signal()
    staticMetaObject: Any = None
    kAddFolderToolTip = 'Adds a new directory to your export structure'
    kAddFileToolTip = 'Adds new file entry to the export structure'
    kRemoveToolTip = 'Deletes the selected file entry from the export structure'
    kStructurePathToolTip = 'This structure defines the path into which the exported content will be written. See the tokens listed within the tooltip to build unique paths for each item exported.'
    kStructureContentToolTip = 'The content written into the structure is defined by the export task selected here.'
    PaintDeviceMetric: Any = None
    RenderFlag: Any = None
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
    changeEvent: Any = None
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
    dropEvent: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    effectiveWinId: Any = None
    emit: Any = None
    ensurePolished: Any = None
    enterEvent: Any = None
    event: Any = None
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
    frameSize: Any = None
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
    minimumHeight: Any = None
    minimumSize: Any = None
    minimumSizeHint: Any = None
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
    setGeometry: Any = None
    setGraphicsEffect: Any = None
    setHidden: Any = None
    setInputMethodHints: Any = None
    setLayout: Any = None
    setLayoutDirection: Any = None
    setLocale: Any = None
    setMask: Any = None
    setMaximumHeight: Any = None
    setMaximumSize: Any = None
    setMaximumWidth: Any = None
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
    sizeHint: Any = None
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
