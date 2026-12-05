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
    
    
    #keep in mind that sets are unordered, shouldn't matter though because i will create a seperate set for folder and files
    folders = set()
    components = set()
    pages = set()
    
    folders.update(["src/Components", "src/Components/Home", "src/Components/About", "src/Pages"])
    components.update(["src/Components/Home/Home.css", "src/Components/About/About.css", "src/Components/Home/Home.jsx", "src/Components/About/About.jsx"])
    pages.update(["src/Pages/HomePage.jsx", "src/Pages/AboutPage.jsx"])
    
    print("This script creates 1 css file and 2 jsx files for each component.")
    print("This script will create 2 components by default, do you want any additional components?")
    print("1. Yes")
    print("2. No")

    choice = input("Enter your choice: ").strip().lower()

    if any(word in choice for word in ["1", "yes" ]):
        print("how many additional components do you want?")
        choice = input("Enter your choice: ").strip().lower()
        choice = int(choice)
        
        for i in range(choice):
            component = input("Enter the component name: ").strip()
            if "." in component:
                component = component.split(".")[0]
                
            
            
            component = component.capitalize()
            cFolder =f"src/Components/{component}"
            folders.add(cFolder)
            
            cFile =f"src/Components/{component}/{component}.jsx"
            cStyleFile =f"src/Components/{component}/{component}.css"
            components.add(cFile)
            components.add(cStyleFile)
            
            page =f"src/Pages/{component}Page.jsx"
            pages.add(page)
            
            
            

    for folder in folders:
        folder = Path(path) / folder
        folder.mkdir(parents=True, exist_ok=True)
    
    
    for file in components:
        
        substring = file.rsplit("/", 1)[1]
        name = substring.split(".")[0]
        if ".jsx" in substring:
            
            #using f requires me to escape every curly bracket so i will use string placeholders instead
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
            
    
    imports = ""
    routes = ""
    navbar_elements = ""
    
    nav_content = textwrap.dedent("""
        import { Link } from "react-router-dom";
         
        function Navbar(){
            return(
                <>
                    <nav>
                        <ul>
                            
                        </ul>
                    </nav>

                </>
            )
            
        };
        export default Navbar;
    """)
    
    nav_line_list = []
    for line in nav_content.splitlines():
        nav_line_list.append(line)
        
    for index, line in enumerate(nav_content.splitlines()):
        if "<ul>" in line:
            nav_start_space = len(line) - len(line.lstrip()) + 4 # + 4 is added after subtraction so same as len(line) + 4 - len(line.lstrip())
            nav_start_index = index + 1
            break


    for file in pages:
        substring = file.rsplit("/", 1)[1]
        component_name = substring.split("Page")[0]
        imports += f'import {component_name} from "./Pages/{component_name}Page.jsx";\n'
        
        
            
    
    
    app_content = textwrap.dedent(""" 
        import {BrowserRouter, Routes, Route} from "react-router-dom";
        %s
        import Navbar from "./Navbar.jsx";


        function App() {
            return(
                <>
                    <BrowserRouter>
                        <Navbar></Navbar>
                        <Routes>
                            
                        </Routes>
                    </BrowserRouter>
                </>
            )
        }

        export default App;
    """)% imports
    
    app_line_list = []
    for line in app_content.splitlines():
        app_line_list.append(line)
        
    
        
    for index, line in enumerate(app_content.splitlines()):
        if "<Routes>" in line:
            app_start_space = len(line) - len(line.lstrip()) + 4
            app_start_index = index + 1
            break
    
    
    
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
        
        if component_name == "Home":
            route_path = "/"
        else:
            route_path =f"/{component_name.lower()}"
        
        navbar_elements += " " * nav_start_space + f'<li><Link to="{route_path}">{component_name}</Link></li>\n'
        
        routes += " " * app_start_space + f'<Route path="{route_path}" element={{<{component_name} />}} />\n'
        
        
        
    nav_line_list.insert(nav_start_index, navbar_elements)
    nav_content = "\n".join(nav_line_list)
    file = Path(path) / "src" / "Navbar.jsx"
    file.write_text(nav_content, encoding="utf-8")
    
    app_line_list.insert(app_start_index, routes)
    app_content = "\n".join(app_line_list)
    file = Path(path) / "src" / "App.jsx"
    file.write_text(app_content, encoding="utf-8")
        
except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")
    exit()


print("\nScript ran successfully")
print("If you delete your project, you won't be able to run this script in the same folder again") #Not sure why this happens though, it just fails silently

print(f"\nIn the terminal, type cd {project_name} and then npm run dev")

#tried adjust naming convention to match the python but alot of the variables are still camelcase, im too lazy to change them