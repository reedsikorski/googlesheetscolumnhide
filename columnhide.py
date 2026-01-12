function onOpen() {
  var ui = SpreadsheetApp.getUi();
  ui.createMenu('Column Visibility')
      .addItem('Show All Columns', 'showAllColumns')
      .addSeparator()
      .addItem('Hide Conventions (Dark Orange 1 Columns)', 'hideOrangeColumns')
      .addItem('Hide Spelling (Light Orange 3 Columns)', 'hideLightOrangeColumns')
      .addSeparator()
      .addItem('Hide Yellow Columns', 'hideYellowColumns')
      .addSeparator()
      .addItem('Hide Words Per Minute (Dark Green 1 Columns)', 'hideDarkGreenColumns')
      .addItem('Hide Vocab (Light Cornflower Blue 3 Columns)', 'hideLightCBlueColumns')
      .addItem('Hide Answering Questions (Light Magenta 3 Columns)', 'hideLightMagentaColumns')
      .addToUi();
}

function hideColumnsByColor(targetColor) {
  var sheet = SpreadsheetApp.getActiveSheet();
  var lastColumn = sheet.getLastColumn();
  var headerRow = 1;
  
  for (var col = 1; col <= lastColumn; col++) {
    var cell = sheet.getRange(headerRow, col);
    var background = cell.getBackground().toLowerCase();
    
    if (background === targetColor.toLowerCase()) {
      sheet.hideColumns(col);
    }
  }
}

function hideLightOrangeColumns() {
  hideColumnsByColor("#fce5cd");
}

function hideOrangeColumns() {
  hideColumnsByColor("#e69138");
}

function hideYellowColumns() {
  hideColumnsByColor("#ffd966");
}

function hidePinkColumns() {
  hideColumnsByColor("#ea9999");
}

function hideDarkGreenColumns() {
  hideColumnsByColor("#6aa84f");
}

function hideLightCBlueColumns() {
  hideColumnsByColor("#c9daf8");
}

function hideLightMagentaColumns() {
  hideColumnsByColor("#ead1dc");
}

function showAllColumns() {
  var sheet = SpreadsheetApp.getActiveSheet();
  var lastColumn = sheet.getLastColumn();
  
  if (lastColumn > 0) {
    sheet.showColumns(1, lastColumn);
  }
}
