package main

import (
	"fmt"

	. "swigtests/director_using_member_scopes"
)

type GoBase struct{}

func (p *GoBase) SetWindowGrab__SWIG_0(win NativeWindowType, grab bool) int {
	return 100
}

type GoSDL struct{}

func (p *GoSDL) SetWindowGrab__SWIG_2(win NativeWindowType, grab bool) int {
	return 100
}

type GoACSDL struct{}

func (p *GoACSDL) SetWindowGrab__SWIG_3(win NativeWindowType, grab bool) int {
	return 100
}

func (p *GoACSDL) SetWindowGrab__SWIG_0(s string, val int) int {
	return 200
}

var passed, failed int

func check(name string, want int, f func() int) {
	got, perr := 0, interface{}(nil)
	func() {
		defer func() { perr = recover() }()
		got = f()
	}()
	if perr != nil {
		failed++
		fmt.Printf("FAIL %s: panic: %v\n", name, perr)
	} else if got != want {
		failed++
		fmt.Printf("FAIL %s: got %d, want %d\n", name, got, want)
	} else {
		passed++
	}
}

func main() {
	nwt := NewNativeWindowType()

	// Ordinary overload control: no using declaration, no director subclass.
	b := NewApplicationContextBase()
	check("Base(nwt,true)", 0, func() int { return b.SetWindowGrab(nwt, true) })
	check("Base(true)", 5, func() int { return b.SetWindowGrab(true) })
	check("Base()", 5, func() int { return b.SetWindowGrab() })

	// Ordinary director control: no using declaration.
	db := NewDirectorApplicationContextBase(&GoBase{})
	check("DirBase call(nwt,true)", 100, func() int { return ApplicationContextBaseCall_setWindowGrab(db, nwt, true) })
	check("DirBase(nwt,true)", 100, func() int { return db.SetWindowGrab(nwt, true) })
	check("DirBase(true)", 5, func() int { return db.SetWindowGrab(true) })

	// Non-virtual overloads brought in by a using declaration, non-director object.
	s := NewApplicationContextSDL()
	check("SDL(nwt,true)", 10, func() int { return s.SetWindowGrab(nwt, true) })
	check("SDL(true)", 5, func() int { return s.SetWindowGrab(true) })
	check("SDL()", 5, func() int { return s.SetWindowGrab() })

	a := NewACSDL()
	check("ACSDL(nwt,true)", 10, func() int { return a.SetWindowGrab(nwt, true) })
	check("ACSDL(hi,0)", 1, func() int { return a.SetWindowGrab("hi", 0) })
	check("ACSDL(true)", 5, func() int { return a.SetWindowGrab(true) })

	// Virtual dispatch from C++ to the Go override.
	ds := NewDirectorApplicationContextSDL(&GoSDL{})
	check("DirSDL base call(nwt,true)", 100, func() int { return ApplicationContextBaseCall_setWindowGrab(ds, nwt, true) })
	check("DirSDL call(nwt,true)", 100, func() int { return ApplicationContextSDLCall_setWindowGrab(ds, nwt, true) })

	da := NewDirectorACSDL(&GoACSDL{})
	check("DirACSDL ACB call(nwt,true)", 100, func() int { return ACBCall_setWindowGrab(da, nwt, true) })
	check("DirACSDL ACB call(hi,0)", 200, func() int { return ACBCall_setWindowGrab(da, "hi", 0) })
	check("DirACSDL call(nwt,true)", 100, func() int { return ACSDLCall_setWindowGrab(da, nwt, true) })
	check("DirACSDL call(hi,0)", 200, func() int { return ACSDLCall_setWindowGrab(da, "hi", 0) })

	// Go-side calls on director objects of the using-declaration classes.
	check("DirSDL(nwt,true)", 100, func() int { return ds.SetWindowGrab(nwt, true) })
	check("DirSDL(true)", 5, func() int { return ds.SetWindowGrab(true) })
	check("DirSDL()", 5, func() int { return ds.SetWindowGrab() })
	check("DirACSDL(nwt,true)", 100, func() int { return da.SetWindowGrab(nwt, true) })
	check("DirACSDL(hi,0)", 200, func() int { return da.SetWindowGrab("hi", 0) })
	check("DirACSDL(true)", 5, func() int { return da.SetWindowGrab(true) })

	fmt.Printf("director_using_member_scopes: %d passed, %d failed\n", passed, failed)
	if failed != 0 {
		panic(fmt.Sprintf("%d checks failed", failed))
	}
}
