// A board asks a slow feed for the next train, by way of a stand-in that keeps each answer.

const liveFeed = {
  trains: new Map([
    ['Park', { line: 'Red', minutes: 3 }],
    ['Harbour', { line: 'Blue', minutes: 6 }],
  ]),
  asked: 0,
  nextTrain(station) {
    console.log(`feed asked: ${station}`);
    this.asked++; // one more slow trip
    return this.trains.get(station);
  },
};

function standIn(feed) {
  const memory = new Map();
  return {
    nextTrain(station) {
      let train = memory.get(station);
      if (!train) {
        train = feed.nextTrain(station);
        memory.set(station, train);
      }
      return train;
    },
  };
}

function board(feed, station) {
  const { line, minutes } = feed.nextTrain(station);
  console.log(`${station}: ${line} in ${minutes} min`);
}

const feed = standIn(liveFeed);
const questions = ['Park', 'Park', 'Harbour'];
for (const station of questions) {
  board(feed, station);
}
console.log(`${questions.length} questions, feed asked ${liveFeed.asked} times`);
