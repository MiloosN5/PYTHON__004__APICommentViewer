# PYTHON__004__APICommentViewer

## Project Overview 
- **name**: API Comment Viewer
- **type**: GUI app
- **Live**: [❌]

## Preview

<img src="./previews/preview_1.png">

## Description 
- API Comment Viewer is a beginner-friendly Python project demonstrating how to interact with a REST API and present live data through a simple GUI interface.
- It provides two display modes: 
    - users can view fetched comments either as ***plain text*** in a ***scrollable textbox***, or 
    - as individual ***cards***, each showing the comment’s name, email, and body.
- The app connects to the https://jsonplaceholder.typicode.com/comments endpoint and dynamically displays comment information in a Tkinter window using CustomTkinter.

## Benefits
- This project helps beginners understand: 
    - modular project structure, 
    - API communication using requests, and 
    - GUI building with Tkinter.
- It’s a practical example that bridges backend data fetching with frontend visualization, showing how to display live API data in real time.
- Developers can easily adjust the number of comments to fetch by changing the limit argument in the ```fetch_comments``` function, allowing them to experiment with API data size and performance.

## Implementation Approach

- **Threaded Fetching**: Data is fetched in a separate thread, ensuring the GUI remains fully responsive during network requests. This demonstrates best practice for handling potentially slow API calls in a Tkinter application.
- **GUI Updates with after**: Once the data is fetched, ```after(0, ...)``` is used to update GUI widgets from the main thread. This approach prevents conflicts between threads and ensures thread-safe updates of textboxes, labels, and other widgets.

## Problem / Malfunction

- When switching to ***Text Mode*** while the UI currently displays ***Card Mode*** and the scroll position is at the bottom, the newly fetched comments in Text Mode are not immediately visible, even if you manually scroll back to the top.
- The ***Text Mode*** display works correctly only if the previous ***Card Mode*** view was scrolled close to the top.


## Tools & Techniques Used
- **Language**: Python (3.13)
- **Modules/libraries**
    - **customtkinter** [modern GUI widgets and buttons]
    - **tkinter** [basic window and layout management - *in this case used only for messagebox dialogs*]
    - **threading** [for ```fetching comments``` process in the background]
    - **time** [to simulate a network delay ```sleep(1)``` before fetching data]
    - **rich** [to enhance console output with colors and formatted text for better UX] 
    - **requests** [used to perform HTTP GET requests to the REST API endpoint and retrieve comment data]
- **GUI**
    - **messagebox** [to display potential errors through a built-in popup dialog window]
    - **CTk** [represents the main application window, serving as the root of the GUI]
    - **variables (StringVar, BooleanVar)** [reactive control variables used to store and automatically reflect changes in widget states or user selections]
    - **CTkLabel** [displays the main title or other text within the interface]
    - **CTkFrame** [used as a containter for layout organization (e.g. control section for fetching, or a card for each fetched comment)]
    - **CTkButton** [triggers actions such as initiating data fetching]
    - **CTkRadioButton** [allows mode selection between different display options (e.g., text or card view)]
    - **CTkScrollableFrame** [a scrollable container used to hold multiple comment elements, especially when text length varies]
    - **CTkTextbox** [used for displaying comments in text mode, functioning like a multiline text area where content is added dynamically using ```insert```]
    - **CTkFont** [provides advanced text styling capabilities for elements such as labels or buttons (e.g., bold, italic, custom size)]
- **Control flow**
    - **for ... in** [```for comment in comments:```]
    - **def ***(functions)***** [```def main():```]
    - **if/else** [```state='normal' if self.fetch_btn_enabled.get() else 'disabled'```]
    - **return**
- **Features**
    - **docstring** [```"""Separate (new) Thread for the upcoming data"""```]
    - **lambda** [```lambda: self.display_comments(comments)```] 
    - **Thread** [```threading.Thread(target=self.threaded_fetch_comments).start()```]   
    - **API request/response** [```response = requests.get(API_URL)```]   
- **Built-in Functions/Methods**
    - [```super(), enumerate()```]
    - **class** — [```__init__```]
- **External Functions**
    - **CTk (from ***CustomTkinter***)** — [```mainloop```]
    - **Tkinter/CustomTkinter (all widgets)** — [```winfo_children(), destroy(), configure(), grid()```]
    - **Variable class (from ***Tkinter***)** — [```trace_add()```] 
    - **Console object (from ***rich***)** — [```print()```] 
    - **requests** — [```get(), json()```] 
    - **Response object (from ***requests***)** — [```raise_for_status()```] 
    - **time** — [```sleep()```] 
    - **Thread class (from ***threading***)** — [```start()```] 
- **Built-in/Custom/External Types**
    - **boolean** [```self.fetch_btn_enabled = ctk.BooleanVar(value=True)```]
    - **string** [```self.display_mode = ctk.StringVar(value="text")```]
    - **enumerate object** [```for i, comment in enumerate(comments):```]
    - **sequence (list)** [```data = response.json()```]
    - **mapping (dict)** [```for comment in comments:```]
    - **class** [```class CommentApp(ctk.CTk):```]
    - **def ***(functions)***** [```def threaded_fetch_comments(self):```]
    - **Thread** [```threading.Thread(target=self.threaded_fetch_comments)```]
- **Built-in variable**
    - ***__name__*** [```if __name__ == "__main__```]
- **Error Handling**
    - ***try ... except***
    - **Exception (class)**
    - **RequestException (class)**
  
## Running Locally
1. Clone the repository

   ```bash
   git clone https://github.com/MiloosN5/PYTHON__004__APICommentViewer.git
   cd PYTHON__004__APICommentViewer
   
2. Set Up a Virtual Environment (Optional) & Activate
    ```bash
    python -m venv venv # cross-platform, default Python version (whichever is first in PATH)
    # or
    py -3.12 -m venv venv # on Windows, specify exact Python version
    # then 
    venv\Scripts\activate # on Windows
    ```
3. Install Dependencies

   Before installing dependencies, make sure your virtual environment is activated (see step 2 from above)!
    ```bash
    pip install -r requirements.txt
    ```
4. Run the Application
    ```
    python main.py
    ```
5. Select the aappropriate mode (text or card)
6. Click the "Fetch Comments" button to retrieve comments via the API

***Additional:***

7. Update requirements.txt When You Add New Packages

    Whenever you install a new package (e.g. with pip install package-name), make sure to refresh your requirements.txt.

    Run this command to update the file:
    ```bash
        pip freeze > requirements.txt
    ```
8. Enjoy 😎!