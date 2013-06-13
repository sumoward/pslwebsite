<?php

$EmailFrom = Trim(stripslashes($_POST['EmailAddress'])); 
$EmailTo = "sales@principalsystems.com";
$Subject = "Accessed Downloads On Principal Systems Website";
$Name = Trim(stripslashes($_POST['YourName'])); 
$CompanyName = Trim(stripslashes($_POST['CompanyName'])); 
$Email = Trim(stripslashes($_POST['EmailAddress'])); 



$validationOK=true;
if (!$validationOK) {
  print "<meta http-equiv=\"refresh\" content=\"0;URL=download_error.html\">";
  exit;
}


$Body = "";
$Body .= "Name: ";
$Body .= $Name;
$Body .= "\n";
$Body .= "\n";
$Body .= "Company Name: ";
$Body .= $CompanyName;
$Body .= "\n";
$Body .= "\n";
$Body .= "Email Address: ";
$Body .= $Email;
$Body .= "\n";



$success = mail($EmailTo, $Subject, $Body, "From: <$EmailFrom>");


if ($success){
  print "<meta http-equiv=\"refresh\" content=\"0;URL=downloadzone.htm\">";
}
else{
  print "<meta http-equiv=\"refresh\" content=\"0;URL=download_error.html\">";
}
?>