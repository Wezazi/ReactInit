## What does this script do? 
1. Creates a react project from the command variable
2. Runs `npm install` and `npm install react-router-dom`  
3. Removes the `src/App.css` file and removes all content within `src/index.css` without removing the file  
4. Creates these folders: `src/Components`, `src/Components/Home`, `src/Components/About`, `src/Pages`    
5. Creates these files: `/Home/Home.css`, `/About/About.css`, `/Home/Home.jsx`, `/About/About.jsx`  
6. Adds functions and imports the corresponding css file to `Home.jsx` and `About.jsx`  
7. Creates these files, adds functions, and import their corresponding component files: `src/Pages/HomePage.jsx`, `src/Pages/AboutPage.jsx`
8. Creates the `/src/Navbar.jsx` file, adds function to it, creates navbar for homepage & aboutpage inside function, import link to the file  
9. Overwrites `/src/App.jsx` with a new `App.jsx` file that contains all necessary imports and a function with a route to homepage and aboutpage

## How to run this script  
Prerequisites: A windows computer with python installed and added to path  

1. Create a temporary folder on your computer, open a terminal, and clone this repository by typing:    
`git clone https://github.com/Wezazi/ReactInit.git`
2. Navigate inside the cloned repository and move the script.py file to an empty folder where you want to create your react project
3. Open a terminal in the same directory as the script file and run this command:  
`python script.py`
5. Run these commands when the script has finished running:  
`cd <project-name>`  
`npm run dev`

## Other info
This script can't be ran from the same directory more than once even if you delete the previous project. I don't know why, so just copy the script to a new folder when you want to create a new project
