<start>     ::= <elements>

<elements>  ::= <value> (',' <value>)*

<value>     ::= <array> | <string> | <number> | 'true' | 'false' | 'null'

<array>     ::= '[]' | '[' <elements> ']'

<string>    ::= '"' <characters> '"'

<characters>::= <character>*

<character> ::= r'[a-zA-Z0-9]'

<number>    ::= <integer> <fraction>

<integer>   ::= <digit> | <onenine> <digits> | "-" <digit> | "-" <onenine> <digits>

<digits>    ::= <digit> | <digit> <digits>

<digit>     ::= "0" | <onenine>

<onenine>   ::= r'[1-9]'

<fraction>  ::= "" | "." <digits>