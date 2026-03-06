package main

import (
	"context"
	"fmt"
	"os/exec"
)

// App struct
type App struct {
	ctx        context.Context
	backendCmd *exec.Cmd
}

// NewApp creates a new App application struct
func NewApp() *App {
	return &App{}
}

// startup is called when the app starts. The context is saved
// so we can call the runtime methods
func (a *App) startup(ctx context.Context) {
	a.ctx = ctx
	// Start embedded Python backend
	a.startBackend()
}

// startBackend starts the embedded FastAPI backend
func (a *App) startBackend() {
	// TODO: Implement backend startup
	// This will start the Python FastAPI server as a subprocess
	fmt.Println("Starting embedded backend...")
}

// Greet returns a greeting for the given name
func (a *App) Greet(name string) string {
	return fmt.Sprintf("Hello %s, It's show time!", name)
}

// GetServerURL returns the local server URL
func (a *App) GetServerURL() string {
	return "http://localhost:8000"
}
