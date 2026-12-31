// A gate asks what a journey costs. Each extra wraps a fare, and is a fare too.

// A fare is a function. Call it for the price in hundredths, so 300 is 3.00.
const single = () => 300;

// An extra takes a fare and gives back a new one.
const peak = (fare) => () => fare() + 100;
const airport = (fare) => () => fare() + 200;
const railcard = (fare) => () => fare() / 2;

// The gate asks the price and shows it.
function ask(label, fare) {
  console.log(`${label}: ${(fare() / 100).toFixed(2)}`);
}

let fare = single;
ask('single', fare);

fare = peak(fare);
ask('peak', fare);

fare = airport(fare);
ask('peak, airport', fare);

fare = railcard(fare);
ask('peak, airport, railcard', fare);

// the same parts, with the railcard inside the airport
fare = airport(railcard(peak(single)));
ask('peak, railcard, airport', fare);
