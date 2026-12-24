#!/bin/sh
# KIMP: GIMP's Python plug-ins use GTK 3 through GObject introspection;
# GTK made Qt's typelibs come first, so they get the GTK GIMP runs on
GI_TYPELIB_PATH="@TYPELIBDIR@${GI_TYPELIB_PATH:+:$GI_TYPELIB_PATH}"
export GI_TYPELIB_PATH
exec @LIBDIR@/gimp-qtify/gimp-3.2 "$@"
