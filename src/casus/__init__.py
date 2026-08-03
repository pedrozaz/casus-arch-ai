"""Casus-Arch-AI — Assistente de voz/texto 100% local para Arch Linux."""

import contextlib
import ctypes
import os
import site


def _preload_nvidia_libraries() -> None:
    """Pré-carrega bibliotecas NVIDIA CUDA via ctypes para o CTranslate2/Faster-Whisper.

    O LD_LIBRARY_PATH é lido pelo linker dinâmico apenas na inicialização do processo,
    então modificá-lo em runtime não tem efeito. A solução é carregar as .so explicitamente
    com ctypes.cdll.LoadLibrary antes que o CTranslate2 tente um dlopen().
    """
    libs_to_load = ("libcublas.so.12", "libcublasLt.so.12", "libcudnn.so.9")

    for site_dir in site.getsitepackages():
        nvidia_dir = os.path.join(site_dir, "nvidia")
        if not os.path.isdir(nvidia_dir):
            continue

        for sub_dir in ("cublas", "cudnn", "cuda_runtime"):
            lib_dir = os.path.join(nvidia_dir, sub_dir, "lib")
            if not os.path.isdir(lib_dir):
                continue

            for lib_name in libs_to_load:
                lib_path = os.path.join(lib_dir, lib_name)
                if os.path.isfile(lib_path):
                    with contextlib.suppress(OSError):
                        ctypes.cdll.LoadLibrary(lib_path)


_preload_nvidia_libraries()
