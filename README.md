# OOP Differences (JavaScript vs PHP vs Python)

This folder shows the same OOP ideas in three languages:
- `OOP/js`
- `OOP/php`
- `OOP/python`

## 1. Class and Constructor Syntax
- JavaScript: `class Person { constructor(...) { ... } }`
- PHP: `class Person { public function __construct(...) { ... } }`
- Python: `class Person: def __init__(...)`

Main difference: each language uses a different constructor name and method syntax.

## 2. Object Access Syntax
- JavaScript: `obj.method()` and `obj.property`
- PHP: `$obj->method()` and `$obj->property`
- Python: `obj.method()` and `obj.property`

Main difference: PHP uses `->` and `$` for variables.

## 3. Encapsulation (Private Data)
- JavaScript: private fields use `#vin`.
- PHP: private properties use `private $vin`.
- Python: pseudo-private name mangling uses `__vin`.

All three examples protect `vin` and expose it through a getter:
- JS: `getVin()`
- PHP: `getVin()`
- Python: `get_vin()`

## 4. Abstraction
- PHP example uses a real abstract class: `abstract class Vehicle` with `abstract public function move();`
- JavaScript and Python examples use a base class (`Vehicle`) and override `move()` in child classes, but they do not enforce abstraction with a formal abstract keyword in these files.

Main difference: PHP version enforces that children implement `move()`.

## 5. Inheritance
- JavaScript: `class Car extends Vehicle`
- PHP: `class Car extends Vehicle`
- Python: `class Car(Vehicle)`

All versions reuse parent behavior and add child-specific behavior.

## 6. Polymorphism
In all versions, `Car` and `Boat` override `move()`, and a loop calls `move()` on a mixed list/array:
- Same method name
- Different behavior by object type

This is runtime polymorphism in all three languages.

## 7. Visibility and Style Notes
- JavaScript: `#privateField` is strict private.
- PHP: `public`, `protected`, `private` are explicit.
- Python: privacy is by convention/name mangling, not strict access modifiers like PHP.

## Summary
The OOP principles are the same across `js`, `php`, and `python`:
- encapsulation
- abstraction
- inheritance
- polymorphism

The biggest differences are syntax, privacy enforcement style, and how abstraction is declared.