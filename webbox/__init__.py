import os
import webview

class _WebLoader:
    def source(self, directory):
        # Find the exact path to index.html inside the given folder
        html_path = os.path.abspath(os.path.join(directory, 'index.html'))
        
        if not os.path.exists(html_path):
            raise FileNotFoundError(f"Could not find index.html inside '{directory}'")
            
        return html_path

# Create an instance so the user can type `loadweb.source(...)`
loadweb = _WebLoader()

def startweb(site_path, title="My App", width=800, height=600):
    # Create and launch the pywebview window automatically
    webview.create_window(title=title, url=site_path, width=width, height=height)
    webview.start(http_server=True)