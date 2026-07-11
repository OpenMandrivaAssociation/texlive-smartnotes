%global tl_name smartnotes
%global tl_revision 78610

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1
Release:	%{tl_revision}.1
Summary:	Visually anchored margin notes with connector lines and dynamic placement
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/smartnotes
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/smartnotes.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/smartnotes.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides margin notes that automatically choose the left or
right margin based on the note position, so connector lines remain as
short and direct as possible. Its main focus is clear visual anchoring:
notes can point precisely to the relevant place in a sentence while
avoiding unnecessarily long cross-page margin lines. The package also
supports forced side placement, basic overlap avoidance, selectable box
shapes, and an easy global disable option for drafting.

