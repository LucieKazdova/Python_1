# Real Estate Tax Calculator (OOP Project)

This project is a simplified property tax calculator written in Python.
The amount of tax is calculated based on the type of property, its area, usage, and the location coefficient.

## Features
- Uses Object-Oriented Programming principles.
- Supports different types of properties:
- Land
- Estates (plots of land with type categories)
- Residential properties (houses, apartments)
- Commercial properties
  
- Calculates tax based on:
- Property type
- Area (or size)
- Locality coefficient
- Whether the property is used for living or business

## Classes Overview
| Class | Description |
| `Locality` | Stores the name of the locality and its tax coefficient. |
| `Property` | Parent class representing a general property. Contains reference to `Locality`. |
| `Estate` | Subclass for land plots. Includes property type and calculates tax using type-based coefficients. |
| `Residence` | Subclass for apartments/houses. Includes area and commercial/residential usage flag. |

## Example Tax Logic
- Land tax: `area * estate_type_coefficient * locality_coefficient`
- Residence tax: `area * locality_coefficient * 15`
If used for business: the result × 2.

## Example Objects Used for Testing
- Land, area 900 m², locality Manětín, coefficient 0.8 → tax = 612
- House, 120 m², locality Manětín, for living → tax = 1440
- Office, 90 m², locality Brno, commercial → tax = 8100
