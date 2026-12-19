from pydantic import BaseModel, Field, field_validator, model_validator, computed_field, ConfigDict,EmailStr, AnyUrl
from typing import Optional, Literal
from datetime import date


class Category(BaseModel):
    name: Literal['starter', 'main course', 'desert', 'beveregers']


class Model(BaseModel):
    model_config = ConfigDict(
        extra  = 'allow',                #Extra Fields
        frozen = True   ,                #Frozen Model
        strict = True   ,                #Strict Pydantic Model     
        validate_assignment = True       #Validate on Edit
    )

    id: int = Field(..., gt=0, description="item id")
    name: str = Field(..., min_length=3, max_length=50, description="item name")
    price: int | float = Field(..., gt=0, description="item price")
    category: Category = Field(..., description="item category")
    is_available: bool = Field(default=True)
    description: Optional[str] = None
    # email        : EmailStr   -> valid email
    # url          : AnyUrl     -> Valid URL
    # Date         : date       -> Valid date format follow



    #field validation concept -> it only works on only one field 
    @field_validator("name")  #it cant run without argument
    @classmethod
    def title_name(cls, value: str) -> str:  #cls refers to the Model class itself (the blueprint on line 8), rather than a specific item object.#
        #value = "paneer TIKKA"  to  "paneer tikka"
        return value.title()

    #model validator -> sub kuch eak sath kuch karne keliye aur it can work on multiple field 
    @model_validator(mode='after')
    def check_available(self):
        if self.is_available and self.price <= 0:
            raise ValueError('available must have price greater than 0')
        return self

    #ComputedField
    @computed_field  # type: ignore
    @property
    def price_tax(self) -> float:
        return round(self.price * 1.05, 2)

item = Model(
    id=1,
    name="espresso",
    price=30,
    category=Category(name='main course'),
    is_available=True,
    description="good coffee"
)

#print(item)

#input and output serialization
#_________________________________
#in this model_dump() -> object ko convert kar dega dictionary
#this will only work inside  python 

print('Dictionary model_dump()')
print(item.model_dump())
#it give output in dictionaryy format


#2 model_dump_json() -> object over internet and websited ,out of python 

print('JSON model_dump_json()')
print(item.model_dump_json())


#ther is something for testing