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

class QPlainTextEdit(QAbstractScrollArea):
    """
    QPlainTextEdit(self, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
    QPlainTextEdit(self, text: str, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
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
        __init__(self, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
        __init__(self, text: str, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None

        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def anchorAt(self, pos: PySide6.QtCore.QPoint) -> Any:
        """
        anchorAt(self, pos: PySide6.QtCore.QPoint) -> str
        """
        ...
    def appendHtml(self, html: str) -> Any:
        """
        appendHtml(self, html: str) -> None
        """
        ...
    def appendPlainText(self, text: str) -> Any:
        """
        appendPlainText(self, text: str) -> None
        """
        ...
    def backgroundVisible(self) -> Any:
        """
        backgroundVisible(self) -> bool
        """
        ...
    def blockBoundingGeometry(self, block: PySide6.QtGui.QTextBlock) -> Any:
        """
        blockBoundingGeometry(self, block: PySide6.QtGui.QTextBlock) -> PySide6.QtCore.QRectF
        """
        ...
    def blockBoundingRect(self, block: PySide6.QtGui.QTextBlock) -> Any:
        """
        blockBoundingRect(self, block: PySide6.QtGui.QTextBlock) -> PySide6.QtCore.QRectF
        """
        ...
    def blockCount(self) -> Any:
        """
        blockCount(self) -> int
        """
        ...
    def canInsertFromMimeData(self, source: PySide6.QtCore.QMimeData) -> Any:
        """
        canInsertFromMimeData(self, source: PySide6.QtCore.QMimeData) -> bool
        """
        ...
    def canPaste(self) -> Any:
        """
        canPaste(self) -> bool
        """
        ...
    def centerCursor(self) -> Any:
        """
        centerCursor(self) -> None
        """
        ...
    def centerOnScroll(self) -> Any:
        """
        centerOnScroll(self) -> bool
        """
        ...
    def changeEvent(self, e: PySide6.QtCore.QEvent) -> Any:
        """
        changeEvent(self, e: PySide6.QtCore.QEvent) -> None
        """
        ...
    def clear(self) -> Any:
        """
        clear(self) -> None
        """
        ...
    def contentOffset(self) -> Any:
        """
        contentOffset(self) -> PySide6.QtCore.QPointF
        """
        ...
    def contextMenuEvent(self, e: PySide6.QtGui.QContextMenuEvent) -> Any:
        """
        contextMenuEvent(self, e: PySide6.QtGui.QContextMenuEvent) -> None
        """
        ...
    def copy(self) -> Any:
        """
        copy(self) -> None
        """
        ...
    def createMimeDataFromSelection(self) -> Any:
        """
        createMimeDataFromSelection(self) -> PySide6.QtCore.QMimeData
        """
        ...
    def createStandardContextMenu(self) -> Any:
        """
        createStandardContextMenu(self) -> PySide6.QtWidgets.QMenu
        createStandardContextMenu(self, position: PySide6.QtCore.QPoint) -> PySide6.QtWidgets.QMenu
        """
        ...
    def currentCharFormat(self) -> Any:
        """
        currentCharFormat(self) -> PySide6.QtGui.QTextCharFormat
        """
        ...
    def cursorForPosition(self, pos: PySide6.QtCore.QPoint) -> Any:
        """
        cursorForPosition(self, pos: PySide6.QtCore.QPoint) -> PySide6.QtGui.QTextCursor
        """
        ...
    def cursorRect(self) -> Any:
        """
        cursorRect(self) -> PySide6.QtCore.QRect
        cursorRect(self, cursor: PySide6.QtGui.QTextCursor) -> PySide6.QtCore.QRect
        """
        ...
    def cursorWidth(self) -> Any:
        """
        cursorWidth(self) -> int
        """
        ...
    def cut(self) -> Any:
        """
        cut(self) -> None
        """
        ...
    def doSetTextCursor(self, cursor: PySide6.QtGui.QTextCursor) -> Any:
        """
        doSetTextCursor(self, cursor: PySide6.QtGui.QTextCursor) -> None
        """
        ...
    def document(self) -> Any:
        """
        document(self) -> PySide6.QtGui.QTextDocument
        """
        ...
    def documentTitle(self) -> Any:
        """
        documentTitle(self) -> str
        """
        ...
    def dragEnterEvent(self, e: PySide6.QtGui.QDragEnterEvent) -> Any:
        """
        dragEnterEvent(self, e: PySide6.QtGui.QDragEnterEvent) -> None
        """
        ...
    def dragLeaveEvent(self, e: PySide6.QtGui.QDragLeaveEvent) -> Any:
        """
        dragLeaveEvent(self, e: PySide6.QtGui.QDragLeaveEvent) -> None
        """
        ...
    def dragMoveEvent(self, e: PySide6.QtGui.QDragMoveEvent) -> Any:
        """
        dragMoveEvent(self, e: PySide6.QtGui.QDragMoveEvent) -> None
        """
        ...
    def dropEvent(self, e: PySide6.QtGui.QDropEvent) -> Any:
        """
        dropEvent(self, e: PySide6.QtGui.QDropEvent) -> None
        """
        ...
    def ensureCursorVisible(self) -> Any:
        """
        ensureCursorVisible(self) -> None
        """
        ...
    def event(self, e: PySide6.QtCore.QEvent) -> Any:
        """
        event(self, e: PySide6.QtCore.QEvent) -> bool
        """
        ...
    def extraSelections(self) -> Any:
        """
        extraSelections(self) -> List[PySide6.QtWidgets.QTextEdit.ExtraSelection]
        """
        ...
    def find(self, exp: str, options: PySide6.QtGui.QTextDocument.FindFlag = Default(self,QTextDocument.FindFlags)) -> Any:
        """
        find(self, exp: str, options: PySide6.QtGui.QTextDocument.FindFlag = Default(QTextDocument.FindFlags)) -> bool
        find(self, exp: Union[PySide6.QtCore.QRegularExpression, str], options: PySide6.QtGui.QTextDocument.FindFlag = Default(QTextDocument.FindFlags)) -> bool
        """
        ...
    def firstVisibleBlock(self) -> Any:
        """
        firstVisibleBlock(self) -> PySide6.QtGui.QTextBlock
        """
        ...
    def focusInEvent(self, e: PySide6.QtGui.QFocusEvent) -> Any:
        """
        focusInEvent(self, e: PySide6.QtGui.QFocusEvent) -> None
        """
        ...
    def focusNextPrevChild(self, next: bool) -> Any:
        """
        focusNextPrevChild(self, next: bool) -> bool
        """
        ...
    def focusOutEvent(self, e: PySide6.QtGui.QFocusEvent) -> Any:
        """
        focusOutEvent(self, e: PySide6.QtGui.QFocusEvent) -> None
        """
        ...
    def getPaintContext(self) -> Any:
        """
        getPaintContext(self) -> PySide6.QtGui.QAbstractTextDocumentLayout.PaintContext
        """
        ...
    def inputMethodEvent(self, arg__1: PySide6.QtGui.QInputMethodEvent) -> Any:
        """
        inputMethodEvent(self, arg__1: PySide6.QtGui.QInputMethodEvent) -> None
        """
        ...
    def inputMethodQuery(self, property: PySide6.QtCore.Qt.InputMethodQuery) -> Any:
        """
        inputMethodQuery(self, property: PySide6.QtCore.Qt.InputMethodQuery) -> Any
        inputMethodQuery(self, query: PySide6.QtCore.Qt.InputMethodQuery, argument: Any) -> Any
        """
        ...
    def insertFromMimeData(self, source: PySide6.QtCore.QMimeData) -> Any:
        """
        insertFromMimeData(self, source: PySide6.QtCore.QMimeData) -> None
        """
        ...
    def insertPlainText(self, text: str) -> Any:
        """
        insertPlainText(self, text: str) -> None
        """
        ...
    def isReadOnly(self) -> Any:
        """
        isReadOnly(self) -> bool
        """
        ...
    def isUndoRedoEnabled(self) -> Any:
        """
        isUndoRedoEnabled(self) -> bool
        """
        ...
    def keyPressEvent(self, e: PySide6.QtGui.QKeyEvent) -> Any:
        """
        keyPressEvent(self, e: PySide6.QtGui.QKeyEvent) -> None
        """
        ...
    def keyReleaseEvent(self, e: PySide6.QtGui.QKeyEvent) -> Any:
        """
        keyReleaseEvent(self, e: PySide6.QtGui.QKeyEvent) -> None
        """
        ...
    def lineWrapMode(self) -> Any:
        """
        lineWrapMode(self) -> PySide6.QtWidgets.QPlainTextEdit.LineWrapMode
        """
        ...
    def loadResource(self, type: int, name: Union[PySide6.QtCore.QUrl, str]) -> Any:
        """
        loadResource(self, type: int, name: Union[PySide6.QtCore.QUrl, str]) -> Any
        """
        ...
    def maximumBlockCount(self) -> Any:
        """
        maximumBlockCount(self) -> int
        """
        ...
    def mergeCurrentCharFormat(self, modifier: PySide6.QtGui.QTextCharFormat) -> Any:
        """
        mergeCurrentCharFormat(self, modifier: PySide6.QtGui.QTextCharFormat) -> None
        """
        ...
    def mouseDoubleClickEvent(self, e: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mouseDoubleClickEvent(self, e: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def mouseMoveEvent(self, e: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mouseMoveEvent(self, e: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def mousePressEvent(self, e: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mousePressEvent(self, e: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def mouseReleaseEvent(self, e: PySide6.QtGui.QMouseEvent) -> Any:
        """
        mouseReleaseEvent(self, e: PySide6.QtGui.QMouseEvent) -> None
        """
        ...
    def moveCursor(self, operation: PySide6.QtGui.QTextCursor.MoveOperation, mode: PySide6.QtGui.QTextCursor.MoveMode = Instance(self,PySide6.QtGui.QTextCursor.MoveAnchor)) -> Any:
        """
        moveCursor(self, operation: PySide6.QtGui.QTextCursor.MoveOperation, mode: PySide6.QtGui.QTextCursor.MoveMode = Instance(PySide6.QtGui.QTextCursor.MoveAnchor)) -> None
        """
        ...
    def overwriteMode(self) -> Any:
        """
        overwriteMode(self) -> bool
        """
        ...
    def paintEvent(self, e: PySide6.QtGui.QPaintEvent) -> Any:
        """
        paintEvent(self, e: PySide6.QtGui.QPaintEvent) -> None
        """
        ...
    def paste(self) -> Any:
        """
        paste(self) -> None
        """
        ...
    def placeholderText(self) -> Any:
        """
        placeholderText(self) -> str
        """
        ...
    def print_(self, printer: PySide6.QtGui.QPagedPaintDevice) -> Any:
        """
        print_(self, printer: PySide6.QtGui.QPagedPaintDevice) -> None
        """
        ...
    def redo(self) -> Any:
        """
        redo(self) -> None
        """
        ...
    def resizeEvent(self, e: PySide6.QtGui.QResizeEvent) -> Any:
        """
        resizeEvent(self, e: PySide6.QtGui.QResizeEvent) -> None
        """
        ...
    def scrollContentsBy(self, dx: int, dy: int) -> Any:
        """
        scrollContentsBy(self, dx: int, dy: int) -> None
        """
        ...
    def selectAll(self) -> Any:
        """
        selectAll(self) -> None
        """
        ...
    def setBackgroundVisible(self, visible: bool) -> Any:
        """
        setBackgroundVisible(self, visible: bool) -> None
        """
        ...
    def setCenterOnScroll(self, enabled: bool) -> Any:
        """
        setCenterOnScroll(self, enabled: bool) -> None
        """
        ...
    def setCurrentCharFormat(self, format: PySide6.QtGui.QTextCharFormat) -> Any:
        """
        setCurrentCharFormat(self, format: PySide6.QtGui.QTextCharFormat) -> None
        """
        ...
    def setCursorWidth(self, width: int) -> Any:
        """
        setCursorWidth(self, width: int) -> None
        """
        ...
    def setDocument(self, document: PySide6.QtGui.QTextDocument) -> Any:
        """
        setDocument(self, document: PySide6.QtGui.QTextDocument) -> None
        """
        ...
    def setDocumentTitle(self, title: str) -> Any:
        """
        setDocumentTitle(self, title: str) -> None
        """
        ...
    def setExtraSelections(self, selections: Sequence[PySide6.QtWidgets.QTextEdit.ExtraSelection]) -> Any:
        """
        setExtraSelections(self, selections: Sequence[PySide6.QtWidgets.QTextEdit.ExtraSelection]) -> None
        """
        ...
    def setLineWrapMode(self, mode: PySide6.QtWidgets.QPlainTextEdit.LineWrapMode) -> Any:
        """
        setLineWrapMode(self, mode: PySide6.QtWidgets.QPlainTextEdit.LineWrapMode) -> None
        """
        ...
    def setMaximumBlockCount(self, maximum: int) -> Any:
        """
        setMaximumBlockCount(self, maximum: int) -> None
        """
        ...
    def setOverwriteMode(self, overwrite: bool) -> Any:
        """
        setOverwriteMode(self, overwrite: bool) -> None
        """
        ...
    def setPlaceholderText(self, placeholderText: str) -> Any:
        """
        setPlaceholderText(self, placeholderText: str) -> None
        """
        ...
    def setPlainText(self, text: str) -> Any:
        """
        setPlainText(self, text: str) -> None
        """
        ...
    def setReadOnly(self, ro: bool) -> Any:
        """
        setReadOnly(self, ro: bool) -> None
        """
        ...
    def setTabChangesFocus(self, b: bool) -> Any:
        """
        setTabChangesFocus(self, b: bool) -> None
        """
        ...
    def setTabStopDistance(self, distance: float) -> Any:
        """
        setTabStopDistance(self, distance: float) -> None
        """
        ...
    def setTextCursor(self, cursor: PySide6.QtGui.QTextCursor) -> Any:
        """
        setTextCursor(self, cursor: PySide6.QtGui.QTextCursor) -> None
        """
        ...
    def setTextInteractionFlags(self, flags: PySide6.QtCore.Qt.TextInteractionFlag) -> Any:
        """
        setTextInteractionFlags(self, flags: PySide6.QtCore.Qt.TextInteractionFlag) -> None
        """
        ...
    def setUndoRedoEnabled(self, enable: bool) -> Any:
        """
        setUndoRedoEnabled(self, enable: bool) -> None
        """
        ...
    def setWordWrapMode(self, policy: PySide6.QtGui.QTextOption.WrapMode) -> Any:
        """
        setWordWrapMode(self, policy: PySide6.QtGui.QTextOption.WrapMode) -> None
        """
        ...
    def showEvent(self, arg__1: PySide6.QtGui.QShowEvent) -> Any:
        """
        showEvent(self, arg__1: PySide6.QtGui.QShowEvent) -> None
        """
        ...
    def tabChangesFocus(self) -> Any:
        """
        tabChangesFocus(self) -> bool
        """
        ...
    def tabStopDistance(self) -> Any:
        """
        tabStopDistance(self) -> float
        """
        ...
    def textCursor(self) -> Any:
        """
        textCursor(self) -> PySide6.QtGui.QTextCursor
        """
        ...
    def textInteractionFlags(self) -> Any:
        """
        textInteractionFlags(self) -> PySide6.QtCore.Qt.TextInteractionFlag
        """
        ...
    def timerEvent(self, e: PySide6.QtCore.QTimerEvent) -> Any:
        """
        timerEvent(self, e: PySide6.QtCore.QTimerEvent) -> None
        """
        ...
    def toPlainText(self) -> Any:
        """
        toPlainText(self) -> str
        """
        ...
    def undo(self) -> Any:
        """
        undo(self) -> None
        """
        ...
    def wheelEvent(self, e: PySide6.QtGui.QWheelEvent) -> Any:
        """
        wheelEvent(self, e: PySide6.QtGui.QWheelEvent) -> None
        """
        ...
    def wordWrapMode(self) -> Any:
        """
        wordWrapMode(self) -> PySide6.QtGui.QTextOption.WrapMode
        """
        ...
    def zoomIn(self, range: int = 1) -> Any:
        """
        zoomIn(self, range: int = 1) -> None
        """
        ...
    def zoomInF(self, range: float) -> Any:
        """
        zoomInF(self, range: float) -> None
        """
        ...
    def zoomOut(self, range: int = 1) -> Any:
        """
        zoomOut(self, range: int = 1) -> None
        """
        ...
    LineWrapMode: Any = None
    copyAvailable = Signal()
    cursorPositionChanged = Signal()
    selectionChanged = Signal()
    blockCountChanged = Signal()
    modificationChanged = Signal()
    textChanged = Signal()
    updateRequest = Signal()
    undoAvailable = Signal()
    redoAvailable = Signal()
    staticMetaObject: Any = None
    PaintDeviceMetric: Any = None
    RenderFlag: Any = None
    Shadow: Any = None
    Shape: Any = None
    SizeAdjustPolicy: Any = None
    StyleMask: Any = None
    acceptDrops: Any = None
    accessibleDescription: Any = None
    accessibleName: Any = None
    actionEvent: Any = None
    actions: Any = None
    activateWindow: Any = None
    addAction: Any = None
    addActions: Any = None
    addScrollBarWidget: Any = None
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
    cornerWidget: Any = None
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
    drawFrame: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    effectiveWinId: Any = None
    emit: Any = None
    ensurePolished: Any = None
    enterEvent: Any = None
    eventFilter: Any = None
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
    heightForWidth: Any = None
    heightMM: Any = None
    hide: Any = None
    hideEvent: Any = None
    horizontalScrollBar: Any = None
    horizontalScrollBarPolicy: Any = None
    inherits: Any = None
    initPainter: Any = None
    initStyleOption: Any = None
    inputMethodHints: Any = None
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
    maximumViewportSize: Any = None
    maximumWidth: Any = None
    metaObject: Any = None
    metric: Any = None
    midLineWidth: Any = None
    minimumHeight: Any = None
    minimumSize: Any = None
    minimumSizeHint: Any = None
    minimumWidth: Any = None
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
    restoreGeometry: Any = None
    saveGeometry: Any = None
    screen: Any = None
    scroll: Any = None
    scrollBarWidgets: Any = None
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
    setCornerWidget: Any = None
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
    setHorizontalScrollBar: Any = None
    setHorizontalScrollBarPolicy: Any = None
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
    setSizeAdjustPolicy: Any = None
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
    setVerticalScrollBar: Any = None
    setVerticalScrollBarPolicy: Any = None
    setViewport: Any = None
    setViewportMargins: Any = None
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
    setupViewport: Any = None
    sharedPainter: Any = None
    show: Any = None
    showFullScreen: Any = None
    showMaximized: Any = None
    showMinimized: Any = None
    showNormal: Any = None
    signalsBlocked: Any = None
    size: Any = None
    sizeAdjustPolicy: Any = None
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
    verticalScrollBar: Any = None
    verticalScrollBarPolicy: Any = None
    viewport: Any = None
    viewportEvent: Any = None
    viewportMargins: Any = None
    viewportSizeHint: Any = None
    visibleRegion: Any = None
    whatsThis: Any = None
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
