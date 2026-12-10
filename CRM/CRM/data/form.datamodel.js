load("//innogy/scripty/Transformers_ph.js");

function allTrue(fields) {
	for (var i = 0; i < fields.length; i++) {
		if (!fields[i].valueOf()) {
			return false;
		}
	}
	return true;
}
