<h1 align='center'>Function Representation</h1>

<h2>dataStructures/ds7-multivariate</h2>

F(x):

<img width="858" height="85" alt="image" src="https://github.com/user-attachments/assets/1804653d-b837-40e1-867e-150a50e6df21" />

```
( + ((2x^2 3y^1 4x^0 ))^ (((2x^2 3z^1 4x^0 ))) + (-3(Tan(((2x^2 3x^1 4x^0 ))^ -1))) (((2x^2 3z^1 4x^0 ))^ (((2x^2 3x^1 4x^0 )))))^ (((2x^2 3x^1 4x^0 )))
```

Datastructure:
```py
functionPY = functionMain(
    
    Parameters= ['X','Y','Z'],
    MainFunction=[

        functionDS(
            functionFlag=FunctionFlag.POLY,
            terms=[
                Term(2, 2, variable='x'),
                Term(3, 1, variable='y'),
                Term(4, 0,variable='x')
            ],
            FunctionAsExponent=functionDS(
                functionFlag=FunctionFlag.POLY,
                terms=[
                    Term(2, 2,variable='x'),
                    Term(3, 1,variable='z'),
                    Term(4, 0,variable='x')],
            )

        ),


        functionDS(
            functionFlag=FunctionFlag.TRIG,
            functionType=FunctionType.TAN,
            generalCoefficient=-3,
            nestedFunction=functionDS(
                functionFlag=FunctionFlag.POLY,
                terms=[Term(2, 2,variable='x'), Term(3, 1,variable='x'), Term(4, 0,variable='x')],
                functionExponent=-1
            )
        ),

    ],
    FunctionAsExponentMAIN=functionDS(
        functionFlag=FunctionFlag.POLY,
        terms=[
            Term(2, 2,variable='x'),
            Term(3, 1,variable='x'),
            Term(4, 0,variable='x')],
    ),
    productFunction=[
        functionDS(
            functionFlag=FunctionFlag.POLY,
            terms=[
                Term(2, 2,variable='x'),
                Term(3, 1,variable='z'),
                Term(4, 0,variable='x')],
            FunctionAsExponent=functionDS(
                functionFlag=FunctionFlag.POLY,
                terms=[
                    Term(2, 2,variable='x'),
                    Term(3, 1,variable='x'),
                    Term(4, 0,variable='x')],
            )
        )
    ]
)
```


DataType:
```py
class FunctionFlag(Enum):
    POLY = "P"
    TRIG = "T"


class FunctionType(Enum):
    TAN = "Tan"
    COS = "Cos"
    SIN = "Sin"


@dataclass
class Term:
    coefficient: float
    exponent: float
    variable: str


@dataclass
class functionDS:
    functionFlag: FunctionFlag
    generalCoefficient: Optional[float] = None
    terms: Optional[List[Term]] = None
    functionType: Optional[FunctionType] = None
    nestedFunction: Optional["functionDS"] = None
    functionExponent: Optional[float] = None
    # f(x)g(x) as a term only
    productFunctionTERM: Optional[List["functionMain"]] = None
    FunctionAsExponent: Optional[List["functionDS"]] = None


@dataclass
class functionMain:
    MainFunction: List[functionDS]
    FunctionAsExponentMAIN: Optional[List["functionDS"]] = None

    productFunction: Optional[List["functionMain"]] = None

    Parameters: Optional[List[str]] = None # We need them to help with the function - even in product and nested
```

<h2>dataStructures/ds6-product-exp</h2>

F(x):

<img width="821" height="86" alt="image" src="https://github.com/user-attachments/assets/050985ae-d536-452f-a414-912b78a1fb70" />


```
( + ((2X^2 3X^1 4X^0 ))^ (((2X^2 3X^1 4X^0 ))) + (-3(Tan(((2X^2 3X^1 4X^0 ))^ -1))) (((2X^2 3X^1 4X^0 ))^ (((2X^2 3X^1 4X^0 )))))^ (((2X^2 3X^1 4X^0 )))
```

Datastructure:
```py
functionPY = functionMain(
    MainFunction=[

        functionDS(
            functionFlag=FunctionFlag.POLY,
            terms=[
                Term(2, 2),
                Term(3, 1),
                Term(4, 0)
            ],
            FunctionAsExponent=functionDS(
                functionFlag=FunctionFlag.POLY,
                terms=[
                    Term(2, 2),
                    Term(3, 1),
                    Term(4, 0)],
            )

        ),


        functionDS(
            functionFlag=FunctionFlag.TRIG,
            functionType=FunctionType.TAN,
            generalCoefficient=-3,
            nestedFunction=functionDS(
                functionFlag=FunctionFlag.POLY,
                terms=[Term(2, 2), Term(3, 1), Term(4, 0)],
                functionExponent=-1
            )
        ),

    ],
    FunctionAsExponentMAIN=functionDS(
        functionFlag=FunctionFlag.POLY,
        terms=[
            Term(2, 2),
            Term(3, 1),
            Term(4, 0)],
    ),
    productFunction=[
        functionDS(
            functionFlag=FunctionFlag.POLY,
            terms=[
                Term(2, 2),
                Term(3, 1),
                Term(4, 0)],
            FunctionAsExponent=functionDS(
                functionFlag=FunctionFlag.POLY,
                terms=[
                    Term(2, 2),
                    Term(3, 1),
                    Term(4, 0)],
            )
        )
    ]
)
```

Datatype definitions
```py
class FunctionFlag(Enum):
    POLY = "P"
    TRIG = "T"


class FunctionType(Enum):
    TAN = "Tan"
    COS = "Cos"
    SIN = "Sin"


@dataclass
class Term:
    coefficient: float
    exponent: float


@dataclass
class functionDS:
    functionFlag: FunctionFlag
    generalCoefficient: Optional[float] = None
    terms: Optional[List[Term]] = None
    functionType: Optional[FunctionType] = None
    nestedFunction: Optional["functionDS"] = None
    functionExponent: Optional[float] = None
    # f(x)g(x) as a term only
    productFunctionTERM: Optional[List["functionMain"]] = None
    FunctionAsExponent: Optional[List["functionDS"]] = None


@dataclass
class functionMain:
    MainFunction: List[functionDS]
    FunctionAsExponentMAIN: Optional[List["functionDS"]] = None

    productFunction: Optional[List["functionMain"]] = None
```
