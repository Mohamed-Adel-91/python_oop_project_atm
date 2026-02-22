// Simple Class

class Person{
    constructor(name, age){
        this.name = name;
        this.age = age;
    }

    printall(){
        console.log(`Name: ${this.name} Age: ${this.age}`);
    }
}

const myName = new Person("Mohamed","35")
myName.printall();