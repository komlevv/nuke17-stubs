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

class ScriptInputArea(QPlainTextEdit):
    """
    QPlainTextEdit(self, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
    QPlainTextEdit(self, text: str, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
    """
    userChangedEvent = Signal()
    def __init__(self, output, editor, parent=None, language='blink') -> Any:
        """
        __init__(self, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None
        __init__(self, text: str, parent: Optional[PySide6.QtWidgets.QWidget] = None) -> None

        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def lineNumberAreaWidth(self) -> Any:
        """

        """
        ...
    def updateLineNumberAreaWidth(self) -> Any:
        """

        """
        ...
    def updateLineNumberArea(self, rect, dy) -> Any:
        """

        """
        ...
    def resizeEvent(self, event) -> Any:
        """
        resizeEvent(self, e: PySide6.QtGui.QResizeEvent) -> None
        """
        ...
    def getFontFromHieroPrefs(self) -> Any:
        """

        """
        ...
    def getFontFromNukePrefs(self) -> Any:
        """

        """
        ...
    def setFontFromPrefs(self) -> Any:
        """

        """
        ...
    def showEvent(self, event) -> Any:
        """
        showEvent(self, arg__1: PySide6.QtGui.QShowEvent) -> None
        """
        ...
    def lineNumberAreaPaintEvent(self, event) -> Any:
        """

        """
        ...
    def highlightCurrentLine(self) -> Any:
        """

        """
        ...
    def highlightErrorLine(self) -> Any:
        """

        """
        ...
    def keyPressEvent(self, event) -> Any:
        """
        keyPressEvent(self, e: PySide6.QtGui.QKeyEvent) -> None
        """
        ...
    def focusOutEvent(self, event) -> Any:
        """
        focusOutEvent(self, e: PySide6.QtGui.QFocusEvent) -> None
        """
        ...
    def insertIndent(self, tc) -> Any:
        """

        """
        ...
    def commentSelected(self) -> Any:
        """

        """
        ...
    def ExtendSelectionToCompleteLines(self, tc) -> Any:
        """

        """
        ...
    def increaseIndentationSelected(self) -> Any:
        """

        """
        ...
    def decreaseIndentationSelected(self) -> Any:
        """

        """
        ...
    def completionsForToken(self, token) -> Any:
        """

        """
        ...
    def completeTokenUnderCursor(self, token) -> Any:
        """

        """
        ...
    def insertCompletion(self, completion) -> Any:
        """

        """
        ...
    def completerHighlightChanged(self, highlighted) -> Any:
        """

        """
        ...
    def getErrorLineFromTraceback(self, tracebackStr) -> Any:
        """

        """
        ...
    def runScript(self) -> Any:
        """

        """
        ...
    staticMetaObject: Any = None
    LineWrapMode: Any = None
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
    anchorAt: Any = None
    appendHtml: Any = None
    appendPlainText: Any = None
    autoFillBackground: Any = None
    backgroundRole: Any = None
    backgroundVisible: Any = None
    backingStore: Any = None
    baseSize: Any = None
    blockBoundingGeometry: Any = None
    blockBoundingRect: Any = None
    blockCount: Any = None
    blockCountChanged: Any = None
    blockSignals: Any = None
    canInsertFromMimeData: Any = None
    canPaste: Any = None
    centerCursor: Any = None
    centerOnScroll: Any = None
    changeEvent: Any = None
    childAt: Any = None
    childEvent: Any = None
    children: Any = None
    childrenRect: Any = None
    childrenRegion: Any = None
    clear: Any = None
    clearFocus: Any = None
    clearMask: Any = None
    close: Any = None
    closeEvent: Any = None
    colorCount: Any = None
    connect: Any = None
    connectNotify: Any = None
    contentOffset: Any = None
    contentsMargins: Any = None
    contentsRect: Any = None
    contextMenuEvent: Any = None
    contextMenuPolicy: Any = None
    copy: Any = None
    copyAvailable: Any = None
    cornerWidget: Any = None
    create: Any = None
    createMimeDataFromSelection: Any = None
    createStandardContextMenu: Any = None
    createWinId: Any = None
    createWindowContainer: Any = None
    currentCharFormat: Any = None
    cursor: Any = None
    cursorForPosition: Any = None
    cursorPositionChanged: Any = None
    cursorRect: Any = None
    cursorWidth: Any = None
    customContextMenuRequested: Any = None
    customEvent: Any = None
    cut: Any = None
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
    doSetTextCursor: Any = None
    document: Any = None
    documentTitle: Any = None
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
    ensureCursorVisible: Any = None
    ensurePolished: Any = None
    enterEvent: Any = None
    event: Any = None
    eventFilter: Any = None
    extraSelections: Any = None
    find: Any = None
    findChild: Any = None
    findChildren: Any = None
    firstVisibleBlock: Any = None
    focusInEvent: Any = None
    focusNextChild: Any = None
    focusNextPrevChild: Any = None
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
    getPaintContext: Any = None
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
    inputMethodEvent: Any = None
    inputMethodHints: Any = None
    inputMethodQuery: Any = None
    insertAction: Any = None
    insertActions: Any = None
    insertFromMimeData: Any = None
    insertPlainText: Any = None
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
    isReadOnly: Any = None
    isRightToLeft: Any = None
    isSignalConnected: Any = None
    isTopLevel: Any = None
    isUndoRedoEnabled: Any = None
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
    lineWrapMode: Any = None
    loadResource: Any = None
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
    maximumBlockCount: Any = None
    maximumHeight: Any = None
    maximumSize: Any = None
    maximumViewportSize: Any = None
    maximumWidth: Any = None
    mergeCurrentCharFormat: Any = None
    metaObject: Any = None
    metric: Any = None
    midLineWidth: Any = None
    minimumHeight: Any = None
    minimumSize: Any = None
    minimumSizeHint: Any = None
    minimumWidth: Any = None
    modificationChanged: Any = None
    mouseDoubleClickEvent: Any = None
    mouseGrabber: Any = None
    mouseMoveEvent: Any = None
    mousePressEvent: Any = None
    mouseReleaseEvent: Any = None
    move: Any = None
    moveCursor: Any = None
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
    overwriteMode: Any = None
    paintEngine: Any = None
    paintEvent: Any = None
    painters: Any = None
    paintingActive: Any = None
    palette: Any = None
    parent: Any = None
    parentWidget: Any = None
    paste: Any = None
    physicalDpiX: Any = None
    physicalDpiY: Any = None
    placeholderText: Any = None
    pos: Any = None
    previousInFocusChain: Any = None
    print_: Any = None
    property: Any = None
    raise_: Any = None
    receivers: Any = None
    rect: Any = None
    redirected: Any = None
    redo: Any = None
    redoAvailable: Any = None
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
    scrollContentsBy: Any = None
    selectAll: Any = None
    selectionChanged: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setAcceptDrops: Any = None
    setAccessibleDescription: Any = None
    setAccessibleName: Any = None
    setAttribute: Any = None
    setAutoFillBackground: Any = None
    setBackgroundRole: Any = None
    setBackgroundVisible: Any = None
    setBaseSize: Any = None
    setCenterOnScroll: Any = None
    setContentsMargins: Any = None
    setContextMenuPolicy: Any = None
    setCornerWidget: Any = None
    setCurrentCharFormat: Any = None
    setCursor: Any = None
    setCursorWidth: Any = None
    setDisabled: Any = None
    setDocument: Any = None
    setDocumentTitle: Any = None
    setEnabled: Any = None
    setExtraSelections: Any = None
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
    setLineWrapMode: Any = None
    setLocale: Any = None
    setMask: Any = None
    setMaximumBlockCount: Any = None
    setMaximumHeight: Any = None
    setMaximumSize: Any = None
    setMaximumWidth: Any = None
    setMidLineWidth: Any = None
    setMinimumHeight: Any = None
    setMinimumSize: Any = None
    setMinimumWidth: Any = None
    setMouseTracking: Any = None
    setObjectName: Any = None
    setOverwriteMode: Any = None
    setPalette: Any = None
    setParent: Any = None
    setPlaceholderText: Any = None
    setPlainText: Any = None
    setProperty: Any = None
    setReadOnly: Any = None
    setScreen: Any = None
    setShortcutAutoRepeat: Any = None
    setShortcutEnabled: Any = None
    setSizeAdjustPolicy: Any = None
    setSizeIncrement: Any = None
    setSizePolicy: Any = None
    setStatusTip: Any = None
    setStyle: Any = None
    setStyleSheet: Any = None
    setTabChangesFocus: Any = None
    setTabOrder: Any = None
    setTabStopDistance: Any = None
    setTabletTracking: Any = None
    setTextCursor: Any = None
    setTextInteractionFlags: Any = None
    setToolTip: Any = None
    setToolTipDuration: Any = None
    setUndoRedoEnabled: Any = None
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
    setWordWrapMode: Any = None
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
    tabChangesFocus: Any = None
    tabStopDistance: Any = None
    tabletEvent: Any = None
    testAttribute: Any = None
    textChanged: Any = None
    textCursor: Any = None
    textInteractionFlags: Any = None
    thread: Any = None
    timerEvent: Any = None
    toPlainText: Any = None
    toolTip: Any = None
    toolTipDuration: Any = None
    topLevelWidget: Any = None
    tr: Any = None
    underMouse: Any = None
    undo: Any = None
    undoAvailable: Any = None
    ungrabGesture: Any = None
    unsetCursor: Any = None
    unsetLayoutDirection: Any = None
    unsetLocale: Any = None
    update: Any = None
    updateGeometry: Any = None
    updateMicroFocus: Any = None
    updateRequest: Any = None
    updatesEnabled: Any = None
    verticalScrollBar: Any = None
    verticalScrollBarPolicy: Any = None
    viewport: Any = None
    viewportEvent: Any = None
    viewportMargins: Any = None
    viewportSizeHint: Any = None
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
    wordWrapMode: Any = None
    x: Any = None
    y: Any = None
    zoomIn: Any = None
    zoomInF: Any = None
    zoomOut: Any = None
