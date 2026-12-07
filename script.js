// Giga Pet Project 2
// Unique jQuery methods used for this project: .on() and .html().
var pet_info = { name: 'Buddy', weight: 20, happiness: 50, energy: 50 };

var messages = {
  treat: 'Yum! Buddy loved the treat.',
  play: 'That was fun! Buddy is happy.',
  exercise: 'Great workout! Buddy feels healthier.',
  rest: 'Zzz... Buddy is feeling refreshed.'
};

var devtoolsDemoData = [
  { action: 'treat', happinessChange: 10, energyChange: 0 },
  { action: 'play', happinessChange: 8, energyChange: -5 },
  { action: 'exercise', happinessChange: -3, energyChange: -10 },
  { action: 'rest', happinessChange: 4, energyChange: 15 }
];

$(function() {
  checkAndUpdatePetInfoInHtml();

  console.info('Giga Pet loaded successfully. Open the DevTools Lab to begin.');
  console.log('Project 3 ready:', { petName: pet_info.name, currentEnergy: pet_info.energy });

  // .on() is one of Khushi Patel's two unique jQuery methods.
  $('.button-container').on('click', 'button', function() {
    var buttonClasses = this.className;
    var action = buttonClasses.indexOf('treat-button') !== -1 ? 'treat' :
      buttonClasses.indexOf('play-button') !== -1 ? 'play' :
      buttonClasses.indexOf('exercise-button') !== -1 ? 'exercise' : 'rest';
    performAction(action);
  });

  $('#run-logs').on('click', runConsoleDemonstrations);
  $('#run-404').on('click', trigger404Error);
  $('#run-type-error').on('click', triggerTypeError);
  $('#run-violation').on('click', triggerViolation);
  $('#run-debug').on('click', runDebugWorkflow);
});

function runConsoleDemonstrations() {
  console.info('Info: console demonstration started.');
  console.log('Log: Buddy has', pet_info.energy, 'energy points.');
  console.warn('Warning: treats increase Buddy\'s weight.');
  console.error('Error example: this message is intentionally generated for Project 3.');
  console.table(devtoolsDemoData);
  console.group('Buddy status group');
  console.log('Name:', pet_info.name);
  console.log('Weight:', pet_info.weight);
  console.log('Happiness:', pet_info.happiness);
  console.log('Energy:', pet_info.energy);
  console.groupEnd();
  console.log('%cCUSTOM: Giga Pet debugging is active', 'color: #2563eb; background: #dbeafe; font-weight: bold; padding: 4px;');
}

function trigger404Error() {
  console.info('Browser error demo: requesting a missing asset.');
  fetch('missing-devtools-demo-file.json');
}

function triggerTypeError() {
  console.info('Browser error demo: attempting to read a property from null.');
  var missingPet = null;
  // This line intentionally creates a TypeError for the Console screenshot.
  return missingPet.name;
}

function triggerViolation() {
  console.info('Browser performance demo: starting a long-running click handler.');
  var start = performance.now();
  while (performance.now() - start < 120) {
    // Intentionally busy work. Chrome may report a [Violation] message.
  }
  console.warn('Long task finished. Check the Console for a [Violation] message.');
}

function runDebugWorkflow() {
  var output = document.querySelector('#debug-output');
  var energyBefore = pet_info.energy;
  var exerciseCost = 10;
  var projectedEnergy = energyBefore - exerciseCost;
  var status = projectedEnergy >= 0 ? 'enough energy' : 'not enough energy';
  console.log('Debug workflow values:', { energyBefore: energyBefore, exerciseCost: exerciseCost, projectedEnergy: projectedEnergy, status: status });
  output.textContent = 'Projected energy: ' + projectedEnergy + ' (' + status + '). Set a breakpoint on the projectedEnergy line and inspect the variables.';
}

function performAction(action) {
  if (action === 'treat') {
    pet_info.happiness += 10;
    pet_info.weight += 2;
  } else if (action === 'play') {
    pet_info.happiness += 8;
    pet_info.weight -= 1;
    pet_info.energy -= 5;
  } else if (action === 'exercise') {
    pet_info.happiness -= 3;
    pet_info.weight -= 2;
    pet_info.energy -= 10;
  } else if (action === 'rest') {
    pet_info.happiness += 4;
    pet_info.energy += 15;
  }
  checkAndUpdatePetInfoInHtml();
  showPetMessage(messages[action]);
}

function checkAndUpdatePetInfoInHtml() {
  checkPetStatsBeforeUpdating();
  updatePetInfoInHtml();
}

function checkPetStatsBeforeUpdating() {
  pet_info.weight = Math.max(0, pet_info.weight);
  pet_info.happiness = Math.max(0, pet_info.happiness);
  pet_info.energy = Math.max(0, pet_info.energy);
}

function updatePetInfoInHtml() {
  $('.name').text(pet_info.name);
  $('.weight').text(pet_info.weight);
  $('.happiness').text(pet_info.happiness);
  $('.energy').text(pet_info.energy);
}

function showPetMessage(message) {
  // .html() is the second unique jQuery method used in this project.
  $('.pet-message').html(message);
}
