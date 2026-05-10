// messy_code.js — refactor target for Week 1 mini-project.
// See INSTRUCTIONS.md for tasks. Edit this file in place.

const TAX_RATE = 0.07;

let xx = 0;

function calculatePrice(items) {
    for (let i = 0; i < items.length; i++) {
        xx += items[i].price;
    }
    xx = xx * (1 + 0.07);
    return xx;
}

function printAll(items) {
    // console.log("first line");
    // console.log("second line");
    // console.log("third line");
}

function logEvents() {
    console.log("DEBUG: starting");
    console.log("DEBUG: midway");
    console.log("DEBUG: done");
}

let userData = {
name: "alice",
    age: 30,
        role: "engineer",
              active: true,
};

function deprecated() {
    return "do not use";
}

function main() {
    let total = calculatePrice([{ price: 10 }, { price: 20 }]);
    console.log(xx);
    return total;
}

main();
