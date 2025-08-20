import os
import subprocess
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class LaTeXHandler(FileSystemEventHandler):
    def __init__(self, latex_file):
        self.latex_file = latex_file
        self.last_modified = time.time()
        
    def on_modified(self, event):
        if event.src_path == self.latex_file:
            # Debounce multiple events
            current_time = time.time()
            if current_time - self.last_modified > 1:
                self.last_modified = current_time
                self.render_pdf()
    
    def render_pdf(self):
        """Render the LaTeX file to PDF"""
        try:
            # Get directory and filename
            dir_path = os.path.dirname(self.latex_file)
            
            # Run pdflatex twice to ensure all references are resolved
            for _ in range(2):
                subprocess.run(
                    ['pdflatex', '-interaction=nonstopmode', self.latex_file],
                    cwd=dir_path,
                    check=True
                )
            
            print(f"✨ PDF rendered successfully!")
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Error rendering PDF: {e}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")


def watch_latex_file(latex_file):
    """Watch a LaTeX file for changes and render to PDF"""
    if not os.path.exists(latex_file):
        raise FileNotFoundError(f"LaTeX file not found: {latex_file}")
    
    # Initial render
    handler = LaTeXHandler(latex_file)
    handler.render_pdf()
    
    # Set up file watcher
    observer = Observer()
    observer.schedule(handler, os.path.dirname(latex_file), recursive=False)
    observer.start()
    
    print(f"👀 Watching {latex_file} for changes...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n🛑 Stopping resume-agent...")
    
    observer.join()


if __name__ == "__main__":
    # Get the absolute path to the LaTeX template
    current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    latex_file = os.path.join(current_dir, "templates", "resume.tex")
    
    watch_latex_file(latex_file) 