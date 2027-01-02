from enum import Enum, auto

class Types(Enum):
	# literals
	NUMBER     = auto()
	STRING     = auto()
	IDENTIFIER = auto()
	BOOLEAN    = auto()

	# Keywords
	FN    = auto()
	IF    = auto()
	ELIF  = auto()
	ELSE  = auto()
	FOR   = auto()
	WHILE = auto()
	RET   = auto()
	LET   = auto()
	CONST = auto()
	CLASS = auto()

	# operations
	PLUS   = auto() # +
	MINUS  = auto() # -
	STAR   = auto() # *
	SLASH  = auto() # /
	ASSIGN = auto() # =
	EQUAL  = auto() # ==
	NEQUAL = auto() # !=
	LT     = auto() # <
	LTE    = auto() # <=
	GT     = auto() # >
	GTE    = auto() # >=
	AND    = auto() # &&
	OR     = auto() # ||
	NOT    = auto() # !
	B_AND  = auto() # & bitwise AND
	B_OR   = auto() # | bitwise OR
	B_XOR  = auto() # ^ bitwise XOR
	B_NOT  = auto() # !! bitwise NOT

	# punctuation
	LPAREN    = auto() # (
	RPAREN    = auto() # )
	LBRACE    = auto() # {
	RBRACE    = auto() # }
	LBRACT    = auto() # [
	RBRACT    = auto() # ]
	COMMA     = auto() # ,
	SEMICOLON = auto() # ;

	EOF = auto() # end of file

KEYWORDS = {
	"fn":    Types.FN,
	"if":    Types.IF,
	"elif":  Types.ELIF,
	"else":  Types.ELSE,
	"ret":   Types.RET,
	"let":   Types.LET,
	"const": Types.CONST,
	"while": Types.WHILE,
	"for":   Types.FOR,
	"class": Types.CLASS,
	"true":  Types.BOOLEAN,
	"false": Types.BOOLEAN
}
WHITESPACES = (" ", "\t", "\n")
OPERATIONS= {
	"+":  Types.PLUS,
	"-":  Types.MINUS,
	"*":  Types.STAR,
	"/":  Types.SLASH,
	"=":  Types.ASSIGN,
	"==": Types.EQUAL,
	"!=": Types.NEQUAL,
	"<":  Types.LT,
	"<=": Types.LTE,
	">":  Types.GT,
	">=": Types.GTE,
	"&&": Types.AND,
	"||": Types.OR,
	"!":  Types.NOT,
	"&":  Types.B_AND,
	"|":  Types.B_OR,
	"^":  Types.B_XOR,
	"!!": Types.B_NOT
}
OPERATIONS = dict(sorted(OPERATIONS.items(), key=lambda item: len(item[0]), reverse=True))
SYMBOLS = {
	"(": Types.LPAREN,
	")": Types.RPAREN,
	"[": Types.LBRACT,
	"]": Types.RBRACT,
	"{": Types.LBRACE,
	"}": Types.RBRACE,
	";": Types.SEMICOLON,
	",": Types.COMMA
}
TERMINATORS = (";", ")", "]", "}", '"')

class Token:
	def __init__(self, type, value, x, y, source_path):
		self.type  = type
		self.value = value
		self.x     = x
		self.y     = y
		self.path  = source_path

	def __repr__(self):
		return f"Token({self.type.name}, {self.value!r}, {self.x}, {self.y}) from {self.path}"


class Lexer:
	def __init__(self, source):
		self.source_path = source
		self.source = ""
		with open(source, "r", encoding="utf-8") as f:
			self.source = f.read()
		self.x = 1
		self.y = 1
		self.index = 0

		self.tokens = []

		self.source_len = len(self.source)

		self.errors = []
		self.warnings = []

	def look(self, offset = 0):
		if self.index + offset >= self.source_len:
			return ""

		return self.source[ self.index + offset ]
	def take(self):
		if self.index >= self.source_len:
			return ""

		token = self.look()

		if token == "\n":
			self.x = 1
			self.y += 1
		else:
			self.x += 1

		self.index += 1

		return token
	def get_slice(self, start, end):
		return self.source[start:end]
	def is_eof(self):
		return self.index >= self.source_len

	def has_error(self):
		return len(self.errors) != 0
	def has_warning(self):
		return len(self.warnings) != 0

	def print_error(self):
		for err_item in self.errors:
			print(err_item)
	def print_warnings(self):
		for warn in self.warnings:
			print(warn)

	def read_identifier_keywords(self):
		start_pos = self.index
		start_x, start_y = self.x, self.y
		while (self.look().isalpha() or self.look() == "_") and not self.is_eof():
			self.take()

		value = self.source[start_pos:self.index]

		if value in KEYWORDS.keys():
			self.tokens.append( Token(KEYWORDS[value], value, start_x, start_y, self.source_path))
		else:
			self.tokens.append( Token(Types.IDENTIFIER, value, start_x, start_y, self.source_path))
	def read_white_space(self):
		while self.look() in WHITESPACES and not self.is_eof():
			self.take()
	def read_comment(self):
		self.take()
		while self.look() != "#" and not self.is_eof():
			self.take()
	def read_numbers(self):
		start_pos = self.index
		start_x, start_y = self.x, self.y

		# should consume the first part of numbers
		while self.look().isdigit() and not self.is_eof():
			self.take()

		# should print error for number next to a different symbol other than . or whitespaces, for binary, hex or exponential, ill add later
		if self.look() != "." and self.look() not in WHITESPACES and not self.is_eof() and not self.look() in OPERATIONS and not self.look() in SYMBOLS:
			self.errors.append(f"[ Error ][ Lexical Analysis ] invalid number type '{self.get_slice(start_pos, self.index)}' at line {start_x}, column {start_y} from {self.source_path}")
			return

		# check plain numbers pr numbers without decimal
		if self.look() in WHITESPACES or self.is_eof() or self.look() in OPERATIONS or self.look() in SYMBOLS:
			self.tokens.append(Token(Types.NUMBER, self.get_slice(start_pos, self.index), start_x, start_y, self.source_path))
			return
		self.take()
		if not self.look().isdigit():
			self.errors.append(f"[ Error ][ Lexical Analysis ] invalid number type '{self.get_slice(start_pos, self.index)}' at line {start_x}, column {start_y} from {self.source_path}")
			return
		# for decimal numbers
		while self.look().isdigit() and not self.is_eof():
			self.take()

		self.tokens.append(Token(Types.NUMBER, self.get_slice(start_pos, self.index), start_x, start_y, self.source_path))
	def read_operation(self):
		start_x, start_y = self.x, self.y
		for op, type_val in OPERATIONS.items():
			if self.source.startswith(op, self.index):
				self.tokens.append(Token(type_val, op, start_x, start_y, self.source_path))
				for _ in range(len(op)):
					self.take()
				return
	def read_strings(self):
		self.take() # take the "
		start_pos = self.index
		start_x, start_y = self.x, self.y
		while self.look() != "\"" and not self.is_eof():
			self.take()

		value = self.source[start_pos:self.index]
		self.take()
		self.tokens.append(Token(Types.STRING, value, start_x, start_y, self.source_path))
	def read_symbols(self):
		start_x, start_y = self.x, self.y
		symbol = self.take()
		self.tokens.append(Token(SYMBOLS[symbol], symbol, start_x, start_y, self.source_path))

	def parse(self):
		while not self.is_eof():
			if self.look() in WHITESPACES:
				self.read_white_space()
			elif self.look() == "#":
				self.read_comment()
			elif self.look().isalpha() or self.look() == "_":
				self.read_identifier_keywords()
			elif self.look().isdigit():
				self.read_numbers()
			elif self.look() in OPERATIONS.keys():
				self.read_operation()
			elif self.look() == "\"":
				self.read_strings()
			elif self.look() in SYMBOLS.keys():
				self.read_symbols()
			else:
				character = self.take()
				self.warnings.append(f"[ Warning ][ Lexical Analysis ] character \"{character}\" at line {self.y}, column {self.x} from {self.source_path}")

		self.tokens.append(Token(Types.EOF, "", self.x, self.y, self.source_path))
		return self.tokens