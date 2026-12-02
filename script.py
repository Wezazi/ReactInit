import subprocess
from pathlib import Path
import textwrap

project_name = input("enter project name: ").lower()
command = f"npm create vite@latest {project_name} -- --template react --eslint --no-devtools  --no-immediate --no-interactive" #if you don't want to use powershell.exe, you must replace npm with npm.cmd and use the .split() method

try:
    #creates the project
    create_project = subprocess.run(
        ["powershell.exe", "-Command", command],
        capture_output=True,
        text=True,
        check=True
    )
    
    #runs npm install
    command = "npm install"
    navigate = subprocess.run(
        ["powershell.exe", "-Command", command],
        capture_output=True,
        text=True,
        check=True,
        cwd=project_name
    )
    
    #installs react router
    command = "npm install react-router-dom"
    install_router = subprocess.run(
        ["powershell.exe", "-Command", command],
        capture_output=True,
        text=True,
        check=True,
        cwd=project_name
    )
    
    command = "(Get-Location).Path"
    absolute_path = subprocess.run(
        ["powershell.exe", "-Command", command],
        capture_output=True,
        text=True,
        check=True,
        cwd=project_name
    )
    
except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")
    exit()


path = absolute_path.stdout.strip()


try:
    #https://docs.python.org/3/library/pathlib.html
    delete = Path(path) / "src" / "App.css" 
    delete.unlink() #removes file
    
    file = Path(path) / "src" / "index.css" 
    file.write_text("")
    
    folders = [
        "src/Components",
        "src/Components/Home",
        "src/Components/About",
        "src/Pages",   
    ]
    
    for folder in folders:
        folder = Path(path) / folder
        folder.mkdir(parents=True, exist_ok=True)
    
    
    components = [
        "src/Components/Home/Home.css",
        "src/Components/About/About.css",
        "src/Components/Home/Home.jsx",
        "src/Components/About/About.jsx"
    ]
    
    for file in components:
        
        substring = file.rsplit("/", 1)[1]
        name = substring.split(".")[0]
        if ".jsx" in substring:
            
            #using f interprets return as python code so i will use string placeholders instead
            content = textwrap.dedent("""
                import "./%s.css"

                function %s(){
                    return(
                        <>
                            <h2>Hello, this is the %s page</h2>
                        </>
                    )
                }

                export default %s;
            """) % (name, name, name, name)
            
            file = Path(path) / file
            file.write_text(content, encoding="utf-8")
            
        else:
            file = Path(path) / file
            file.touch()
            
    
    pages = [
        "src/Pages/HomePage.jsx",
        "src/Pages/AboutPage.jsx"
    ]
    
    for file in pages:
        substring = file.rsplit("/", 1)[1]
        component_name = substring.split("Page")[0]
        
        content = textwrap.dedent("""
            import %s from "../Components/%s/%s.jsx";

            function %sF(){
                return(
                    <>
                        <%s />
                    
                    </>
                )
            }

            export default %sF;
        """) % (component_name, component_name, component_name, component_name, component_name, component_name)
        
        file = Path(path) / file
        file.write_text(content, encoding="utf-8")
        
        
    content = textwrap.dedent("""
        import { Link } from "react-router-dom";
         
        function Navbar(){
            return(
                <>
                    <nav>
                        <ul>
                            <li> <Link to="/">Home</Link> </li>
                            <li> <Link to="/about">About</Link> </li>
                        
                        </ul>
                    </nav>

                </>
            )
            
        };
        export default Navbar;
    """)
    
    file = Path(path) / "src" / "Navbar.jsx"
    file.write_text(content, encoding="utf-8")
    
    
    content = textwrap.dedent(""" 
        import {BrowserRouter, Routes, Route} from "react-router-dom";
        import Home from "./Pages/HomePage.jsx";
        import About from "./Pages/AboutPage.jsx";
        import Navbar from "./Navbar.jsx";


        function App() {
            return(
                <>
                    <BrowserRouter>
                        <Navbar></Navbar>
                        <Routes>
                            <Route path="/" element={<Home />} />
                            <Route path="/about" element={<About />} />
                        </Routes>
                    </BrowserRouter>
                </>
            )
        }

        export default App;
    """)
    
    
    file = Path(path) / "src" / "App.jsx"
    file.write_text(content, encoding="utf-8")


except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")
    exit()


print("\nScript ran successfully")
print("If you delete your project, you won't be able to run this script in the same folder again") #Not sure why this happens though, it just fails silently

print(f"\nIn the terminal, type cd {project_name} and then npm run dev")