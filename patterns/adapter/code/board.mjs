// The departure board shows the next arrival from any feed that answers in its terms.
// The bus company's feed answers in other terms, so an adapter goes between them.

function showOnBoard(nextArrival) {
  const { line, minutes } = nextArrival();
  console.log(`${line}: ${minutes} min`);
}

const trainFeed = () => ({ line: 'Red', minutes: 3 });

// The bus company's code, not ours to change.
class BusFeed {
  #due = [{ route: 42, seconds: 240 }, { route: 7, seconds: 150 }];

  nextBusDue() {
    return this.#due.shift();
  }
}

// Ours again.
const busAdapter = (busFeed) => () => {
  const { route, seconds } = busFeed.nextBusDue();
  const minutes = Math.ceil(seconds / 60); // rounded up
  return { line: `Bus ${route}`, minutes };
};

showOnBoard(trainFeed);

const busFeed = new BusFeed();
const buses = busAdapter(busFeed);
showOnBoard(buses);
showOnBoard(buses);
