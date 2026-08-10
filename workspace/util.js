function isEven(num) {
    return num % 2 === 0;  // fixed: changed = to === for comparison
}

function reverseString(str) {
    return str.split("").reverse().join("");  // fixed: added () to reverse
}