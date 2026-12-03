import textwrap

navbar_elements = ""
pages = ["About", "Home", "Registration", "Login"]


content = textwrap.dedent("""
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

print(content)

lineList = []
for line in content.splitlines():
    lineList.append(line)

for index, line in enumerate(content.splitlines()):
    if "<ul>" in line:
        startSpace = len(line) - len(line.lstrip()) + 4 # + 4 is added after subtraction
        startIndex = index + 1
        break
    
print(startSpace)
print(startIndex)

for page in pages:
    navbar_elements += " " * startSpace + f'<li><Link to="">{page}</Link></li>\n'

lineList.insert(startIndex, navbar_elements)

content = "\n".join(lineList)
print(content)