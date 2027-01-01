// Adding a train goes the same way on every line. Only the making differs, and each line brings it.

const metroTrain = (name) => ({ name, kind: 'a metro train', doors: 6 });
const tram = (name) => ({ name, kind: 'a tram', doors: 3 });

const amber = { name: 'Amber', makeTrain: metroTrain };
const green = { name: 'Green', makeTrain: tram };

function addTrain(line, trainName) {
  console.log(`${line.name} line needs a train`);
  // Names no kind of train. It asks the line.
  const train = line.makeTrain(trainName);
  console.log(`${train.name} is ${train.kind}`);
  console.log(`${train.name}: ${train.doors} doors checked`);
  console.log(`${train.name} enters service on the ${line.name} line`);
}

addTrain(amber, 'A2');
addTrain(green, 'T5');
