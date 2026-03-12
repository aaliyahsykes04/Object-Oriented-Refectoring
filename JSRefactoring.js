class Shape 
{
    calculateArea(){
        throw new Error ("Method 'calculateArea()' must be implemented.");
    }
}

class Circle extends Shape {
    #radius;

    constructor(radius) {
        super();
        if (radius <= 0) throw new Error ("Radius must be positive.");
        this.#radius = radius;
    }
}
    calculateArea() ;{
        return Math.PI * Math.pow(this.#radius,2);
    }

class Rectangle extends Shape {
    #width;
    #height;

    constructor(w,h){
        super();
        if (w <= 0 || h <=0) throw new Error("Dimenstion must be posititve.");
        this.#width = w;
        this.#height = h;
    }

    calculateArea(){
        return this.#width * this.#height;
    }
}

class UILogger {
    log(message) {
        const display = document.getElementById("status-display");
        if (display) {
            display.innerText = message;
        }
        console.log("Audit Log:", message);
    }
}

class ShapeService {
    constructor(logger){
        this.logger = logger;
        this.history = [];
    }
    
    process(shape){
        const area = shape.calculateArea();
        const msg = 'Processed ${shape.constructor.name} with area ${area.toFixed(2)}';

        this.history.push({msg, time: Date.now()});
        this.logger.log(msg);
    }
}

const logger = new UILogger();
const service = new ShapeService(logger);

try{
    const myCircle = new Circle(10);
    service.process(myCircle);
}

catch (err) {
    console.error(err.message);
}