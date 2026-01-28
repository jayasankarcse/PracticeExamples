from playwright.sync_api import sync_playwright
import os

def html_to_jpeg(html_file, output_file='output.jpg', quality=90, proxy=None):
    """
    Convert HTML file to JPEG using Playwright
    
    Args:
        html_file: Path to the HTML file
        output_file: Output JPEG file name (default: output.jpg)
        quality: JPEG quality 0-100 (default: 90)
        proxy: Proxy configuration dict with 'server', optional 'username', 'password'
               Example: {'server': 'http://proxy.example.com:8080'}
               Example: {'server': 'http://proxy.example.com:8080', 'username': 'user', 'password': 'pass'}
    """
    # Get absolute path of the HTML file
    html_path = os.path.abspath(html_file)
    file_url = f'file:///{html_path.replace(os.sep, "/")}'
    
    with sync_playwright() as p:
        # Launch browser with proxy if provided
        launch_options = {}
        if proxy:
            launch_options['proxy'] = proxy
            print(f"Using proxy: {proxy.get('server')}")
        
        browser = p.chromium.launch(**launch_options)
        page = browser.new_page()
        
        # Navigate to the HTML file
        page.goto(file_url)
        
        # Wait for page to load completely
        page.wait_for_load_state('networkidle')
        
        # Take screenshot and save as JPEG
        page.screenshot(
            path=output_file,
            type='jpeg',
            quality=quality,
            full_page=True  # Capture the entire page
        )
        
        browser.close()
        print(f"✓ Successfully converted {html_file} to {output_file}")

if __name__ == "__main__":
    # Example 1: Convert without proxy
    html_to_jpeg('marriage_biodata.html', 'marriage_biodata.jpg', quality=95)
    
    # Example 2: Convert with proxy (uncomment and configure as needed)
    # proxy_config = {
    #     'server': 'http://proxy.example.com:8080'
    # }
    # html_to_jpeg('marriage_biodata.html', 'marriage_biodata_proxy.jpg', quality=95, proxy=proxy_config)
    
    # Example 3: Convert with authenticated proxy (uncomment and configure as needed)
    # proxy_config = {
    #     'server': 'http://proxy.example.com:8080',
    #     'username': 'your_username',
    #     'password': 'your_password'
    # }
    # html_to_jpeg('marriage_biodata.html', 'marriage_biodata_proxy.jpg', quality=95, proxy=proxy_config)
