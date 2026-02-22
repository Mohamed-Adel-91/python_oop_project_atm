// # OOP advanced topics
// # inheritance
// # polymorphism
// # encapsulation
// # abstraction

class Vehicle {
    #vin; // private field declaration, not accessible outside the class

    constructor(brand, model, vin) {
        this.brand = brand;
        this.model = model;
        this.#vin = vin; // private property or attribute
    }

    getVin() {
        return this.#vin;
    }

    move() {
        console.log(`${this.brand} ${this.model} (VIN: ${this.#vin}) is moving`);
    }
}

class Car extends Vehicle {
    constructor(brand, model, vin, color) {
        super(brand, model, vin);
        this.color = color;
    }

    move() {
        console.log(
        `${this.brand} ${this.model} (VIN: ${this.getVin()}) is moving on the road`,
        );
    }
}

class Boat extends Vehicle {
    move() {
        console.log(
        `${this.brand} ${this.model} (VIN: ${this.getVin()}) is sailing on the sea`,
        );
    }
}

const myCar = new Car("Skoda", "Octavia", "12345", "Red");
const myBoat = new Boat("Yamaha", "WaveRunner", "67890");

const myFleets = [myCar, myBoat];
const toggle = true;

if (toggle) {
    for (const myFleet of myFleets) {
        myFleet.move();
    }
}

console.log(myCar.color);
console.log(myCar.vin);
// console.log(myCar.#vin); // SyntaxError: Private field '#vin' must be declared in an enclosing class
console.log(myCar.getVin());
console.log(myBoat.getVin());
