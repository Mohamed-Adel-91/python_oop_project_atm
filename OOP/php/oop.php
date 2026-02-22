<?php
// # OOP advanced topics
// # inheritance
// # polymorphism
// # encapsulation
// # abstraction 

abstract class Vehicle
{
    protected $brand;
    protected $model;
    private $vin; // private field declaration, not accessible outside the class

    public function __construct($brand, $model, $vin)
    {
        $this->brand = $brand;
        $this->model = $model;
        $this->vin = $vin;
    }
    public function getVin()
    {
        return $this->vin;
    }
    abstract public function move();
}

class Car extends Vehicle {
    private $color;
    public function __construct($brand, $model, $vin, $color)
    {
        parent::__construct($brand, $model, $vin);
        $this->color = $color;
    }

    public function move()
    {
        echo "{$this->brand} {$this->model} (VIN: {$this->getVin()}) is moving on the road \n";
    }

    public function getColor()
    {
        return $this->color;
    }
}

class Boat extends Vehicle {
    public function move()
    {
        echo "{$this->brand} {$this->model} (VIN: {$this->getVin()}) is sailing on the sea \n";
    }
}

$myCar = new Car("Skoda", "Octavia", "12345", "Red");
$myBoat = new Boat("Yamaha", "WaveRunner", "67890");

$myFleets = [$myCar, $myBoat];
$toggle = true;

if ($toggle) {
    foreach ($myFleets as $myFleet) {
        $myFleet->move();
    }
}

// echo $myCar->color; 
// echo $myCar->vin; // SyntaxError: Private property 'vin' must be declared in an enclosing class
echo $myCar->getVin() . "\n";
echo $myCar->getColor() . "\n";
echo $myBoat->getVin() . "\n";

?>