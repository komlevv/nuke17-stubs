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

class Player:
    """
    Object representing a video player in Hiero. Players are used by Viewer objects, and can be retrieved using the player() method of Viewer objects.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def LUT(self,) -> str:
        """
        self.LUT() -> returns the name of the LUT currently in use by the player.

        @return: string
        """
        ...
    def alphaIsTransparent(self,) -> Union[True, False]:
        """
        self.alphaIsTransparent() -> returns whether the player treats the alpha channel as premultiplied transparency (True) or not (False).

        @return: True or False
        """
        ...
    def channels(self,) -> Any:
        """
        self.channels() -> returns channel(s) that the player is currently displaying.

        @return: hiero.ui.Player.Channels object
        """
        ...
    def displayGain(self,) -> float:
        """
        self.displayGain() -> returns the current gain of the player. Defaults to 1.0

        @return: float
        """
        ...
    def displayGamma(self,) -> float:
        """
        self.displayGamma() -> returns the current gamma of the player. Since the viewer displays pixels in linear space, this value defaults to 1.0.

        @return: float
        """
        ...
    def displaySaturation(self,) -> float:
        """
        self.displaySaturation() -> returns the current saturation of the player. Can only be called from the user interface thread. Defaults to 1.0

        @return: float
        """
        ...
    def getCurrentErrorMessage(self,) -> str:
        """
        self.getCurrentErrorMessage() -> Get any error that might be set on this Player

        @return: string
        """
        ...
    def guideOverlay(self,) -> Iterable:
        """
        self.guideOverlay() -> returns the guide overlays displayed in the player.

        @return: sequence of foundry.ui.Drawing
        """
        ...
    def ignorePixelAspectRatio(self,) -> Union[True, False]:
        """
        self.ignorePixelAspectRatio() -> returns whether the player ignores the pixel aspect ratio or not.

        @return: True or False
        """
        ...
    def maskOverlay(self,) -> Any:
        """
        self.maskOverlay() -> returns the drawing used as the mask overlay in the player.

        @return: foundry.ui.Drawing
        """
        ...
    def maskOverlayStyle(self,) -> Any:
        """
        self.maskOverlayStyle() -> returns the current drawing style of the mask overlay used by the player.

        @return: hiero.ui.Player.MaskOverlayStyle
        """
        ...
    def proxyResolution(self,) -> Any:
        """
        self.proxyResolution() -> get the current proxy resolution setting for the player

        @return: Player.ProxyResolution
        """
        ...
    def rect(self,) -> Any:
        """
        self.rect() -> player rectangular area in GL coordinates.

        @return: rectangle
        """
        ...
    def sequence(self,) -> Iterable:
        """
        self.sequence() -> returns the object currently being played.

        @return: hiero.core.Clip object or hiero.core.Sequence object, depending on what is currently playing
        """
        ...
    def setAlphaIsTransparent(self, alphaIsTransparent:bool) -> Any:
        """
        self.setAlphaIsTransparent( alphaIsTransparent ) -> sets whether the player treats the alpha channel as premultiplied transparency.

        @param alphaIsTransparent: True to have the player treat alpha as premultiplied transparency, False otherwise
        """
        ...
    def setChannels(self, channels) -> Any:
        """
        self.setChannels(channels) -> sets the channels to display in the player. It's currently either one of the channels or red, green and blue.

        @param channels: hiero.ui.Player.Channels object
        """
        ...
    def setDisplayGain(self, gain:float) -> Any:
        """
        self.setDisplayGain(gain) -> sets the gain of the player.

        @param gain: float
        """
        ...
    def setDisplayGamma(self, gamma:float) -> Any:
        """
        self.setDisplayGamma(gamma) -> sets the gamma of the player.

        @param gamma: float
        """
        ...
    def setDisplaySaturation(self, saturation:float) -> Any:
        """
        self.setDisplaySaturation(saturation) -> sets the saturation of the player. Can only be called from the user interface thread. 

        @param saturation: float
        """
        ...
    def setGuideOverlay(self, guideOverlays:Iterable) -> Any:
        """
        self.setGuideOverlay(guideOverlays) -> sets the guide overlays to display in the player.

        @param guideOverlays: sequence of foundry.ui.Drawing
        """
        ...
    def setIgnorePixelAspectRatio(self, ignorePixelAspectRatio:bool) -> Any:
        """
        self.setIgnorePixelAspectRatio(ignorePixelAspectRatio) -> tells the player whether or not to display in anamorphic mode.

        @param ignorePixelAspectRatio: True to have the player ignore the pixel aspect ratio, False otherwise
        """
        ...
    def setLUT(self, lut:str) -> Any:
        """
        self.setLUT(lut) -> sets the LUT to use in the player. If the lut doesn't exist, will raise an exception.

        @param lut: string name of the lut to use
        """
        ...
    def setMaskOverlay(self, aspect) -> Any:
        """
        self.setMaskOverlay(aspect) -> sets the drawing to use for the mask overlay.

        @param aspect: foundry.ui.Drawing
        """
        ...
    def setMaskOverlayStyle(self, style) -> Any:
        """
        self.setMaskOverlayStyle(style) -> sets the drawing style of the mask overlay.

        @param style: hiero.ui.Player.MaskOverlayStyle style
        """
        ...
    def setProxyResolution(self, resolution) -> Any:
        """
        self.setProxyResolution(resolution) -> set the player proxy resolution.

        @param resolution: Player.ProxyResolution
        """
        ...
    def setSequence(self,clip) -> Any:
        """
        self.setSequence(clip) -> deprecated; use Viewer.setSequence instead
        """
        ...
    def setWarningOverlay(self, warningOverlay) -> Any:
        """
        self.setWarningOverlay(warningOverlay) -> sets the warning overlay.

        @param warningOverlay: One of the following enums: eWarningNone, eWarningExposure, eWarningPAL or eWarningNTSC
        """
        ...
    def time(self,) -> int:
        """
        self.time() -> gets the time of the playhead.

        @return: frame number
        """
        ...
    def translation(self,) -> float:
        """
        self.translation() -> translation applied to the footage in the player.

        @return: float
        """
        ...
    def warningOverlay(self,) -> Any:
        """
        self.warningOverlay() -> returns player's warningOverlay.

        @return: One of the following enums: eWarningNone, eWarningExposure, eWarningPAL or eWarningNTSC
        """
        ...
    def zoomMode(self,) -> float:
        """
        self.zoomMode() -> current zoom

        @return: float
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    Channels: Any = None
    MaskOverlayStyle: Any = None
    WarningOverlay: Any = None
    ProxyResolution: Any = None
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
