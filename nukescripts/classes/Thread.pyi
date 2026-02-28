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

class Thread(object):
    """
    A class that represents a thread of control.

    This class can be safely subclassed in a limited fashion. There are two ways
    to specify the activity: by passing a callable object to the constructor, or
    by overriding the run() method in a subclass.
    """
    _initialized = False
    def __init__(self, group=None, target=None, name=None, args=(self,), kwargs=None, *, daemon=None) -> Any:
        """
        This constructor should always be called with keyword arguments. Arguments are:

        *group* should be None; reserved for future extension when a ThreadGroup
        class is implemented.

        *target* is the callable object to be invoked by the run()
        method. Defaults to None, meaning nothing is called.

        *name* is the thread name. By default, a unique name is constructed of
        the form "Thread-N" where N is a small decimal number.

        *args* is a list or tuple of arguments for the target invocation. Defaults to ().

        *kwargs* is a dictionary of keyword arguments for the target
        invocation. Defaults to {}.

        If a subclass overrides the constructor, it must make sure to invoke
        the base class constructor (Thread.__init__()) before doing anything
        else to the thread.
        """
        ...
    def _reset_internal_locks(self, is_alive) -> Any:
        """

        """
        ...
    def __repr__(self) -> Any:
        """
        Return repr(self).
        """
        ...
    def start(self) -> Any:
        """
        Start the thread's activity.

        It must be called at most once per thread object. It arranges for the
        object's run() method to be invoked in a separate thread of control.

        This method will raise a RuntimeError if called more than once on the
        same thread object.
        """
        ...
    def run(self) -> Any:
        """
        Method representing the thread's activity.

        You may override this method in a subclass. The standard run() method
        invokes the callable object passed to the object's constructor as the
        target argument, if any, with sequential and keyword arguments taken
        from the args and kwargs arguments, respectively.
        """
        ...
    def _bootstrap(self) -> Any:
        """

        """
        ...
    def _set_ident(self) -> Any:
        """

        """
        ...
    def _set_native_id(self) -> Any:
        """

        """
        ...
    def _set_tstate_lock(self) -> Any:
        """
        Set a lock object which will be released by the interpreter when
        the underlying thread state (see pystate.h) gets deleted.
        """
        ...
    def _bootstrap_inner(self) -> Any:
        """

        """
        ...
    def _stop(self) -> Any:
        """

        """
        ...
    def _delete(self) -> Any:
        """
        Remove current thread from the dict of currently running threads.
        """
        ...
    def join(self, timeout=None) -> Any:
        """
        Wait until the thread terminates.

        This blocks the calling thread until the thread whose join() method is
        called terminates -- either normally or through an unhandled exception
        or until the optional timeout occurs.

        When the timeout argument is present and not None, it should be a
        floating point number specifying a timeout for the operation in seconds
        (or fractions thereof). As join() always returns None, you must call
        is_alive() after join() to decide whether a timeout happened -- if the
        thread is still alive, the join() call timed out.

        When the timeout argument is not present or None, the operation will
        block until the thread terminates.

        A thread can be join()ed many times.

        join() raises a RuntimeError if an attempt is made to join the current
        thread as that would cause a deadlock. It is also an error to join() a
        thread before it has been started and attempts to do so raises the same
        exception.
        """
        ...
    def _wait_for_tstate_lock(self, block=True, timeout=-1) -> Any:
        """

        """
        ...
    name: Any = None
    ident: Any = None
    native_id: Any = None
    def is_alive(self) -> Any:
        """
        Return whether the thread is alive.

        This method returns True just before the run() method starts until just
        after the run() method terminates. See also the module function
        enumerate().
        """
        ...
    daemon: Any = None
    def isDaemon(self) -> Any:
        """
        Return whether this thread is a daemon.

        This method is deprecated, use the daemon attribute instead.
        """
        ...
    def setDaemon(self, daemonic) -> Any:
        """
        Set whether this thread is a daemon.

        This method is deprecated, use the .daemon property instead.
        """
        ...
    def getName(self) -> Any:
        """
        Return a string used for identification purposes only.

        This method is deprecated, use the name attribute instead.
        """
        ...
    def setName(self, name) -> Any:
        """
        Set the name string for this thread.

        This method is deprecated, use the name attribute instead.
        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables
        """
        ...
