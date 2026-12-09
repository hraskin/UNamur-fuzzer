<start>      ::= <element>

<element>    ::= <ws> <value> <ws>

<value>      ::= <object> | <array> | <string> | <number> | 'true' | 'false' | 'null'

<object>     ::= '{' <ws> '}' | '{' <members> '}'

<members>    ::= <member> (',' <member>)*

<member>     ::= <ws> <string> <ws> ':' <element>

<array>      ::= '[' <ws> ']' | '[' <elements> ']'

<elements>   ::= <element> (',' <element>)*

<string>     ::= '"' <characters> '"'

<characters> ::= '' | <character>*

<character>  ::= r'[a-zA-Z0-9]' | <unicode> | <escape>

<unicode>    ::= r'[éèàüçñ€ß中文日本語😀🎉]'

<escape>     ::= '\\n' | '\\t' | '\\"' | '\\\\' | '\\/' | '\\u00e9' | '\\u0000' | '\\u001f'

<number>     ::= <integer> <fraction> <exponent>

<integer>    ::= <digit> | <onenine> <digits> | "-" <digit> | "-" <onenine> <digits>

<digits>     ::= <digit> | <digit> <digits>

<digit>      ::= "0" | <onenine>

<onenine>    ::= r'[1-9]'

<fraction>   ::= "" | "." <digits>

<exponent>   ::= "" | "E" <sign> <digits> | "e" <sign> <digits>

<sign>       ::= "" | "+" | "-"

<ws>         ::= r'[ \n\t\r]'*