document.getElementById('contactform').addEventListener('submit',function(event)
{
    event.preventDefault();
    let name = document.getElementById("person_name").value;
    let mail = document.getElementById("email_id").value;

    let check1 = /^[A-Za-z\s.]+$/;
    let check2 = /^\w+([\.-]?\w+)*@\w+([\.-]?\w+)*(\.\w{2,3})+$/;

    if(!check1.test(name))
    {
        alert("Error please enter your name properly");
        return false; 
    }
    if(!check2.test(mail))
    {
        alert("Error please enter your email id properly");
        return false;   
    }
    alert("Form Successfully submitted");
    document.getElementById('contactform').reset();
    return true; 
     
});