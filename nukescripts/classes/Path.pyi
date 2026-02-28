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

class Path(PurePath):
    """
    PurePath subclass that can make system calls.

    Path represents a filesystem path but unlike PurePath, also offers
    methods to do system calls on path objects. Depending on your system,
    instantiating a Path will return either a PosixPath or a WindowsPath
    object. You can also instantiate a PosixPath or WindowsPath directly,
    but cannot instantiate a WindowsPath on a POSIX system or vice versa.
    """
    __slots__ = ()
    def __new__(self,cls, *args, **kwargs) -> Any:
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
    def _make_child_relpath(self, part) -> Any:
        """

        """
        ...
    def __enter__(self) -> Any:
        """

        """
        ...
    def __exit__(self, t, v, tb) -> Any:
        """

        """
        ...
    def cwd(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return a new path pointing to the current working directory
        (as returned by os.getcwd()).
        """
        ...
    def home(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return a new path pointing to the user's home directory (as
        returned by os.path.expanduser('~')).
        """
        ...
    def samefile(self, other_path) -> Any:
        """
        Return whether other_path is the same or not as this file
        (as returned by os.path.samefile()).
        """
        ...
    def iterdir(self) -> Any:
        """
        Iterate over the files in this directory.  Does not yield any
        result for the special paths '.' and '..'.
        """
        ...
    def _scandir(self) -> Any:
        """

        """
        ...
    def glob(self, pattern) -> Any:
        """
        Iterate over this subtree and yield all existing files (of any
        kind, including directories) matching the given relative pattern.
        """
        ...
    def rglob(self, pattern) -> Any:
        """
        Recursively yield all existing files (of any kind, including
        directories) matching the given relative pattern, anywhere in
        this subtree.
        """
        ...
    def absolute(self) -> Any:
        """
        Return an absolute version of this path by prepending the current
        working directory. No normalization or symlink resolution is performed.

        Use resolve() to get the canonical path to a file.
        """
        ...
    def resolve(self, strict=False) -> Any:
        """
        Make the path absolute, resolving all symlinks on the way and also
        normalizing it.
        """
        ...
    def stat(self, *, follow_symlinks=True) -> Any:
        """
        Return the result of the stat() system call on this path, like
        os.stat() does.
        """
        ...
    def owner(self) -> Any:
        """
        Return the login name of the file owner.
        """
        ...
    def group(self) -> Any:
        """
        Return the group name of the file gid.
        """
        ...
    def open(self, mode='r', buffering=-1, encoding=None, errors=None, newline=None) -> Any:
        """
        Open the file pointed by this path and return a file object, as
        the built-in open() function does.
        """
        ...
    def read_bytes(self) -> Any:
        """
        Open the file in bytes mode, read it, and close the file.
        """
        ...
    def read_text(self, encoding=None, errors=None) -> Any:
        """
        Open the file in text mode, read it, and close the file.
        """
        ...
    def write_bytes(self, data) -> Any:
        """
        Open the file in bytes mode, write to it, and close the file.
        """
        ...
    def write_text(self, data, encoding=None, errors=None, newline=None) -> Any:
        """
        Open the file in text mode, write to it, and close the file.
        """
        ...
    def readlink(self) -> Any:
        """
        Return the path to which the symbolic link points.
        """
        ...
    def touch(self, mode=438, exist_ok=True) -> Any:
        """
        Create this file with the given access mode, if it doesn't exist.
        """
        ...
    def mkdir(self, mode=511, parents=False, exist_ok=False) -> Any:
        """
        Create a new directory at this given path.
        """
        ...
    def chmod(self, mode, *, follow_symlinks=True) -> Any:
        """
        Change the permissions of the path, like os.chmod().
        """
        ...
    def lchmod(self, mode) -> Any:
        """
        Like chmod(), except if the path points to a symlink, the symlink's
        permissions are changed, rather than its target's.
        """
        ...
    def unlink(self, missing_ok=False) -> Any:
        """
        Remove this file or link.
        If the path is a directory, use rmdir() instead.
        """
        ...
    def rmdir(self) -> Any:
        """
        Remove this directory.  The directory must be empty.
        """
        ...
    def lstat(self) -> Any:
        """
        Like stat(), except if the path points to a symlink, the symlink's
        status information is returned, rather than its target's.
        """
        ...
    def rename(self, target) -> Any:
        """
        Rename this path to the target path.

        The target path may be absolute or relative. Relative paths are
        interpreted relative to the current working directory, *not* the
        directory of the Path object.

        Returns the new Path instance pointing to the target path.
        """
        ...
    def replace(self, target) -> Any:
        """
        Rename this path to the target path, overwriting if that path exists.

        The target path may be absolute or relative. Relative paths are
        interpreted relative to the current working directory, *not* the
        directory of the Path object.

        Returns the new Path instance pointing to the target path.
        """
        ...
    def symlink_to(self, target, target_is_directory=False) -> Any:
        """
        Make this path a symlink pointing to the target path.
        Note the order of arguments (link, target) is the reverse of os.symlink.
        """
        ...
    def hardlink_to(self, target) -> Any:
        """
        Make this path a hard link pointing to the same file as *target*.

        Note the order of arguments (self, target) is the reverse of os.link's.
        """
        ...
    def link_to(self, target) -> Any:
        """
        Make the target path a hard link pointing to this path.

        Note this function does not make this path a hard link to *target*,
        despite the implication of the function and argument names. The order
        of arguments (target, link) is the reverse of Path.symlink_to, but
        matches that of os.link.

        Deprecated since Python 3.10 and scheduled for removal in Python 3.12.
        Use `hardlink_to()` instead.
        """
        ...
    def exists(self) -> Any:
        """
        Whether this path exists.
        """
        ...
    def is_dir(self) -> Any:
        """
        Whether this path is a directory.
        """
        ...
    def is_file(self) -> Any:
        """
        Whether this path is a regular file (also True for symlinks pointing
        to regular files).
        """
        ...
    def is_mount(self) -> Any:
        """
        Check if this path is a POSIX mount point
        """
        ...
    def is_symlink(self) -> Any:
        """
        Whether this path is a symbolic link.
        """
        ...
    def is_block_device(self) -> Any:
        """
        Whether this path is a block device.
        """
        ...
    def is_char_device(self) -> Any:
        """
        Whether this path is a character device.
        """
        ...
    def is_fifo(self) -> Any:
        """
        Whether this path is a FIFO.
        """
        ...
    def is_socket(self) -> Any:
        """
        Whether this path is a socket.
        """
        ...
    def expanduser(self) -> Any:
        """
        Return a new path with expanded ~ and ~user constructs
        (as returned by os.path.expanduser)
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    anchor: Any = None
    as_posix: Any = None
    as_uri: Any = None
    drive: Any = None
    is_absolute: Any = None
    is_relative_to: Any = None
    is_reserved: Any = None
    joinpath: Any = None
    match: Any = None
    name: Any = None
    parent: Any = None
    parents: Any = None
    parts: Any = None
    relative_to: Any = None
    root: Any = None
    stem: Any = None
    suffix: Any = None
    suffixes: Any = None
    with_name: Any = None
    with_stem: Any = None
    with_suffix: Any = None
