x64:
	# Load the runner PIC.
	load "bin/runner.o"
	make pic +optimize +gofirst

	# Merge in libraries.
	mergelib "lib/libtcg/libtcg.x64.zip"

	# Opt into dynamic function resolution using the resolve() function.
	dfr "resolve" "ror13" "KERNEL32, NTDLL"
	dfr "resolve_unloaded" "strings"

	# Load the PICO
	load "bin/execute_assembly.test.o"
	make object +optimize

	# Merge in libraries.
	mergelib "lib/libtcg/libtcg.x64.zip"
	mergelib "lib/LibCPLTest/libcpltest.x64.zip"

	# Export as bytes and link as "my_pico".
	export
	link "my_pico"

	# Load the .NET assembly and link as "my_assembly".
	resolve "%ASSEMBLY_PATH"
	load %ASSEMBLY_PATH
	prepend "length"
	link "my_assembly"

	# Patch in arguments to the .NET assembly.
	pack $CMDLINE_BYTES "Z" %CMDLINE
	patch "__CMDLINE__" $CMDLINE_BYTES

	# Export the resulting PIC.
	export
