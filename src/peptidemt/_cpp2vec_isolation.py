"""Read-only Linux x86-64 containment for the CPP2Vec model worker."""

import ctypes
import errno
import os


class _PathRule(ctypes.Structure):
    _layout_ = "ms"  # This kernel record is packed, with no trailing alignment.
    _pack_ = 1
    _fields_ = [("allowed_access", ctypes.c_uint64), ("parent_fd", ctypes.c_int32)]


def _checked(result):
    if result < 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code))
    return result


def restrict_worker(read_dirs, read_files):
    """Permit reads only from the received runtime and exact input paths."""
    if os.uname().machine != "x86_64":
        raise RuntimeError("CPP2Vec isolation requires Linux x86-64")
    libc = ctypes.CDLL(None, use_errno=True)
    libc.syscall.restype = ctypes.c_long
    libc.prctl.argtypes = [ctypes.c_int] + [ctypes.c_ulong] * 4
    seccomp = ctypes.CDLL("libseccomp.so.2")
    seccomp.seccomp_init.argtypes = [ctypes.c_uint]
    seccomp.seccomp_init.restype = ctypes.c_void_p
    seccomp.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    seccomp.seccomp_rule_add.argtypes = [
        ctypes.c_void_p,
        ctypes.c_uint,
        ctypes.c_int,
        ctypes.c_uint,
    ]
    seccomp.seccomp_load.argtypes = [ctypes.c_void_p]
    seccomp.seccomp_release.argtypes = [ctypes.c_void_p]

    # Linux x86-64 landlock_create_ruleset/add_rule/restrict_self.
    abi = _checked(libc.syscall(444, ctypes.c_void_p(), ctypes.c_size_t(0), 1))
    if abi < 3:
        raise RuntimeError("CPP2Vec isolation requires Landlock truncation protection")
    handled = ctypes.c_uint64((1 << 15) - 1)  # Filesystem rights through ABI 3.
    ruleset = _checked(
        libc.syscall(444, ctypes.byref(handled), ctypes.sizeof(handled), 0)
    )
    read_file, read_dir = 1 << 2, 1 << 3
    try:
        for path, rights in (
            *((path, read_file | read_dir) for path in read_dirs),
            *((path, read_file) for path in read_files),
        ):
            fd = os.open(path, os.O_PATH | os.O_CLOEXEC)
            try:
                rule = _PathRule(rights, fd)
                _checked(libc.syscall(445, ruleset, 1, ctypes.byref(rule), 0))
            finally:
                os.close(fd)
        _checked(libc.prctl(38, 1, 0, 0, 0))  # PR_SET_NO_NEW_PRIVS
        _checked(libc.syscall(446, ruleset, 0))
    finally:
        os.close(ruleset)

    context = seccomp.seccomp_init(0x7FFF0000)  # SCMP_ACT_ALLOW
    if not context:
        raise RuntimeError("Could not initialize CPP2Vec seccomp")
    try:
        for name in (
            "socket",
            "socketpair",
            "connect",
            "accept",
            "accept4",
            "bind",
            "listen",
            "execve",
            "execveat",
            "clone",
            "clone3",
            "fork",
            "vfork",
            "ptrace",
            "io_uring_setup",
        ):
            number = seccomp.seccomp_syscall_resolve_name(name.encode())
            if number < 0 or seccomp.seccomp_rule_add(
                context, 0x00050000 | errno.EPERM, number, 0
            ):
                raise RuntimeError(f"Could not restrict {name}")
        if seccomp.seccomp_load(context):
            raise RuntimeError("Could not activate CPP2Vec seccomp")
    finally:
        seccomp.seccomp_release(context)
    return abi
