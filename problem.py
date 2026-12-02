import textwrap

navbar_elements = ""
pages = ["About", "Home", "Registration", "Login"]

for page in pages:
    navbar_elements +=f'<li><Link to="">{page}</Link></li>\n'

content = textwrap.dedent("""
    import { Link } from "react-router-dom";
     
    function Navbar(){
        return(
            <>
                <nav>
                    <ul>
                        %s
                    </ul>
                </nav>

            </>
        )
        
    };
    export default Navbar;
""") % navbar_elements

print(content)