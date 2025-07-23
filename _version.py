"""
ComfyUI BuimenLabo - Version Information
Centralized version management for the unified package
"""

__version__ = "1.0.0"
__version_info__ = (1, 0, 0)

# Package metadata
PACKAGE_NAME = "ComfyUI BuimenLabo"
PACKAGE_TITLE = "ComfyUI BuimenLabo - Unified Package"
AUTHOR = "BuimenLabo"
AUTHOR_EMAIL = "noreply@note.com"
DESCRIPTION = "Comprehensive collection of ComfyUI custom nodes"
URL = "https://github.com/comnote-max/builmenlabo"
BLOG_URL = "https://note.com/hirodream44"
TUTORIAL_URL = "https://note.com/hirodream44/m/ma40278dc5bf0"

# Release information
RELEASE_DATE = "2025-01-22"
LICENSE = "MIT"

# Supported versions
PYTHON_REQUIRES = ">=3.8"
COMFYUI_MIN_VERSION = "0.1.0"

def get_version():
    """Get version string."""
    return __version__

def get_version_info():
    """Get version tuple."""
    return __version_info__

def print_version_info():
    """Print formatted version information."""
    print(f"{PACKAGE_NAME} v{__version__}")
    print(f"Author: {AUTHOR}")
    print(f"Blog: {BLOG_URL}")
    print(f"GitHub: {URL}")