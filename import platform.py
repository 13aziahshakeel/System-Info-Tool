import platform
import locale  # Add this import

print("=== System Information ===")
print("System:", platform.system())
print("Release:", platform.release())
print("Version:", platform.version())
print("Machine:", platform.machine())
print("Processor:", platform.processor())
print("Architecture:", platform.architecture())
print("Node:", platform.node())
print("Platform:", platform.platform())
print("Python Version:", platform.python_version())
print("Python Build:", platform.python_build())
print("Python Compiler:", platform.python_compiler())
print("Python Implementation:", platform.python_implementation())
print("System Locale:", locale.getdefaultlocale())  # Change this lineclear