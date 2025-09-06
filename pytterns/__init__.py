from pytterns.core.decorators import strategy, chain, observer, factory, command
from pytterns.patterns import load

# Provide a runtime __version__ using importlib.metadata when installed.
try:
	from importlib.metadata import version, PackageNotFoundError
	__version__ = None
	# Prefer generated version file from setuptools_scm if present
	try:
		from ._version import __version__ as _scm_version
		__version__ = _scm_version
	except Exception:
		try:
			__version__ = version('pytterns')
		except PackageNotFoundError:
			# Fall back to the previous base version
			__version__ = '0.1.0'
except Exception:
	# importlib.metadata not available (very old Python); use a local fallback
	__version__ = '0.0.0+local'
