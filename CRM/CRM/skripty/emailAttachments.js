function xPathEval(document, expression) {
    var xpath = javax.xml.xpath.XPathFactory.newInstance().newXPath();
    return xpath.evaluate(expression, document, javax.xml.xpath.XPathConstants.STRING);
}

function getChildElements(xmlElement) {
    var childElementNodes = [];    
    var childNodes = xmlElement.getChildNodes();
    for (var i = 0; i < childNodes.getLength(); i++) {
        var childNode = childNodes.item(i);
        if (childNode instanceof org.w3c.dom.Element) {
            childElementNodes.push(childNode);
        }
    }
    return childElementNodes;
}

function iterateInnerElements(dmNode, xmlElement) {
    var childElements = getChildElements(xmlElement);
    for (var i = 0; i < childElements.length; i++) {
        var child = childElements[i];

        var grandchildren = getChildElements(child);
        if (grandchildren.length > 0) {
			var newNode = dmNode.add(dmNode[child.getNodeName()], null);
        	iterateInnerElements(newNode, child);
    	}  else {
        	var newNode = dmNode[child.getNodeName()];
        	if (typeof newNode != "undefined") {
        		var xmlVal = child.getTextContent();
        		var dmVal = null;
            	switch (typeof newNode.valueOf()) {
        		case "string":
        			dmVal = String(xmlVal);
        			break;
        		case "number":
        			dmVal = Number(xmlVal);
        			break;
        		case "boolean":
        			dmVal = (xmlVal == "1");
        			break;
        		case "null":
        		case "undefined":
            		// The datanode definition is missing for the xml element
            		// Currently no error is thrown
        			// throw "Datamodel node " + child.getNodeName() + " does not exists.";
        			break;
    			default:
    				// Should not happen
    				dmVal = xmlVal;
    				break;
            	}
        		
        		dmNode.add(newNode, dmVal);
        	} else {
        		// The datanode definition is missing for the xml element
        		// Currently no error is thrown
        	}
    	}
    }
}

function decodeBase64(input, encoding) {
    var base64Decoder = java.util.Base64.getDecoder();
    var decodedBytes = base64Decoder.decode(input);
    return new java.lang.String(decodedBytes, encoding);
}

function mapBase64Data(currentNode, base64DataNode) {
	if (base64DataNode.instanceCount() > 0) {
		base64DataNode.each(function(binaryData){
			var base64EncodedXML = binaryData.valueOf();		
			var xmlString = decodeBase64(base64EncodedXML, "UTF-8");
			
			var factory = javax.xml.parsers.DocumentBuilderFactory.newInstance();
			var builder = factory.newDocumentBuilder();
			var xmlInput = new org.xml.sax.InputSource(new java.io.StringReader(xmlString));
			var document = builder.parse(xmlInput);
			
			var personalizedId = String(xPathEval(document, "/form/header/form_id").trim());
			if (personalizedId != "") {
				if (currentNode[personalizedId] != null) {
					var personalizedName = String(xPathEval(document, "/form/parameters/KADEL_DOCUMENT_NAME").trim());
					if (personalizedName.length > 0) {
						var personalizedAttachmentNode = currentNode.add(currentNode.personalizedAttachment, personalizedId);
						personalizedAttachmentNode.add(personalizedAttachmentNode.attId, personalizedId);
						personalizedAttachmentNode.add(personalizedAttachmentNode.attName, personalizedName);
						
						var personalizedVer = String(xPathEval(document, "/form/header/verze_alc").trim());
						if (personalizedVer && personalizedVer.length > 0) {
							personalizedAttachmentNode.add(personalizedAttachmentNode.attVersion, personalizedVer);
						}
						
						var genNode = currentNode.add(currentNode[personalizedId], null);
						var documentRootElement = document.getDocumentElement();
						iterateInnerElements(genNode, documentRootElement);						
					} else {
						throw new Error("Personalized attachment: Missing attachment name definition (element KADEL_DOCUMENT_NAME).");;
					}
				} else {
					throw new Error("Personalized attachment: Template id " + personalizedId + " not found.");
				}
			} else {
				// The KADEL_TEMPLATE_ID element is empty (it could be the offline attachment)
			}
			
			var offlineId = String(xPathEval(document, "/form/parameters/KADEL_ATTACH_ID").trim());
			if (offlineId != "") {
				var offlineName = String(xPathEval(document, "/form/parameters/KADEL_ATTACH_NAME").trim());
				
				var offlineAttachmentNode = currentNode.add(currentNode.offlineAttachment, offlineId);
				offlineAttachmentNode.add(offlineAttachmentNode.attId, offlineId);
				offlineAttachmentNode.add(offlineAttachmentNode.attName, offlineName);
			}
		});
	}
}