<?php
// Simple Class

class Person{
    public $name;
    public $age;

    public function __construct($name, $age){
        $this->name = $name;
        $this->age = $age;
    }

    public function printall(){
        echo "Name: " . $this->name . " Age: " . $this->age;
    }
}

$myName = new Person("Mohamed", 35);
$myName->printall();

?>